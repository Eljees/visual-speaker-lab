import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from visual_speaker_lab import associate, fixture, report

class AssociationTests(unittest.TestCase):
    def setUp(self):
        self.turn = dict(start=0, end=1, cluster='cluster-0')
        self.cue = dict(start=0, end=1, endpoint='endpoint-a', epoch='layout-1')

    def test_synthetic_scenario_expected_unknowns(self):
        rows = associate(*fixture())
        self.assertEqual([r['endpoint'] for r in rows], ['endpoint-a','endpoint-b',None,None,None,None])
        self.assertTrue(all(r['person_verified'] is False for r in rows))

    def test_half_open_neighbor_does_not_compete(self):
        rows=associate([self.turn], [self.cue,dict(self.cue,start=1,end=2,endpoint='endpoint-b')])
        self.assertEqual(rows[0]['endpoint'],'endpoint-a')

    def test_partial_cue_does_not_name_endpoint(self):
        self.assertIsNone(associate([self.turn],[dict(self.cue,start=.1)])[0]['endpoint'])

    def test_layout_change_abstains_even_for_same_endpoint(self):
        cues=[dict(self.cue,end=.5),dict(self.cue,start=.5,epoch='layout-2')]
        self.assertEqual(associate([self.turn],cues)[0]['reason'],'layout changed')

    def test_overlapping_audio_turns_abstain(self):
        rows=associate([self.turn,dict(self.turn,start=.5,end=1.5,cluster='cluster-1')],[self.cue])
        self.assertTrue(all(r['endpoint'] is None for r in rows))

    def test_malformed_time_is_rejected(self):
        for value in (True, float('nan'),float('inf'),-1,'0'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                associate([dict(self.turn,start=value)],[self.cue])

    def test_unknown_fields_rejected(self):
        with self.assertRaises(ValueError): associate([dict(self.turn,identity='unset')],[self.cue])

    def test_report_escapes_text(self):
        row=associate([self.turn],[dict(self.cue,endpoint='<script>')])[0]
        self.assertNotIn('<script>',report([row]))
        self.assertIn('&lt;script&gt;',report([row]))

    def test_cli_runs_and_refuses_existing_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            target=Path(tmp)/'demo'
            args=[sys.executable,'visual_speaker_lab.py','--output',str(target)]
            subprocess.run(args,check=True,capture_output=True)
            before=(target/'result.json').read_bytes()
            self.assertTrue((target/'review.html').is_file())
            before = (target/'result.json').read_bytes()
            retry = subprocess.run(args, capture_output=True, text=True)
            self.assertEqual(retry.returncode, 2)
            self.assertIn('Choose a new directory', retry.stderr)
            self.assertNotIn('Traceback', retry.stderr)
            self.assertEqual(before, (target/'result.json').read_bytes())
            self.assertEqual(before,(target/'result.json').read_bytes())

if __name__ == '__main__': unittest.main()
