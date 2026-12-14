'''Synthetic timeline association demo. No capture, inference or identity.'''
import argparse
import html
import json
import math
from pathlib import Path


def number(value):
    return type(value) in (int, float) and math.isfinite(value)


def span(item):
    if not number(item.get('start')) or not number(item.get('end')):
        raise ValueError('finite numeric times required')
    if not 0 <= item['start'] < item['end']:
        raise ValueError('invalid time interval')


def associate(turns, cues):
    '''Join authored endpoint-cue intervals to anonymous audio turns.

    Half-open intervals use a shared synthetic clock in seconds. Only one
    covering cue may support a turn; competing, partial or cross-layout cues
    abstain. This policy is illustrative and is not an accuracy measurement.
    '''
    for turn in turns:
        if set(turn) != {'start', 'end', 'cluster'}:
            raise ValueError('invalid turn fields')
        span(turn)
        if not isinstance(turn['cluster'], str) or not turn['cluster'].startswith('cluster-'):
            raise ValueError('anonymous cluster required')
    for cue in cues:
        if set(cue) != {'start', 'end', 'endpoint', 'epoch'}:
            raise ValueError('invalid cue fields')
        span(cue)
        if not all(isinstance(cue[k], str) and cue[k] for k in ('endpoint', 'epoch')):
            raise ValueError('endpoint and layout epoch required')
    results = []
    for turn in turns:
        hits = [c for c in cues if c['start'] < turn['end'] and turn['start'] < c['end']]
        competing_turn = any(other is not turn and other['start'] < turn['end']
                             and turn['start'] < other['end'] for other in turns)
        endpoint, reason = None, 'missing cue'
        if competing_turn:
            reason = 'overlapping audio turns'
        elif len({c['epoch'] for c in hits}) > 1:
            reason = 'layout changed'
        elif len({c['endpoint'] for c in hits}) > 1:
            reason = 'competing endpoints'
        elif len(hits) == 1 and hits[0]['start'] <= turn['start'] and hits[0]['end'] >= turn['end']:
            endpoint, reason = hits[0]['endpoint'], 'authored cue covers turn'
        elif hits:
            reason = 'partial or fragmented cue'
        results.append(dict(turn, endpoint=endpoint, reason=reason, person_verified=False))
    return results


def fixture():
    '''Entirely authored numbers and opaque identifiers; no source data.'''
    turns = [dict(start=i, end=i+1, cluster='cluster-'+str(i % 2)) for i in range(6)]
    cues = [
        dict(start=0, end=1, endpoint='endpoint-a', epoch='layout-1'),
        dict(start=1, end=2, endpoint='endpoint-b', epoch='layout-1'),
        dict(start=2, end=3, endpoint='endpoint-a', epoch='layout-1'),
        dict(start=2, end=3, endpoint='endpoint-b', epoch='layout-1'),
        dict(start=4, end=4.5, endpoint='endpoint-a', epoch='layout-1'),
        dict(start=4.5, end=5, endpoint='endpoint-a', epoch='layout-2'),
        dict(start=5.25, end=6, endpoint='endpoint-b', epoch='layout-2'),
    ]
    return turns, cues


def report(rows):
    cells = ''.join('<tr>'+''.join('<td>'+html.escape(str(row[k]))+'</td>'
                    for k in ('start', 'end', 'cluster', 'endpoint', 'reason'))+'</tr>' for row in rows)
    return '''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width"><title>Synthetic endpoint timeline</title>
<style>body{font:18px system-ui;max-width:960px;margin:40px auto;padding:16px;color:#17232d}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #aab4bc;padding:12px;text-align:left}
caption{text-align:left;margin:16px 0}code{background:#edf1f4}</style>
<h1>Synthetic endpoint timeline</h1><p>All observations are authored fixture values.
No video, voice, model or person was analyzed. An endpoint can contain several people.
Every person identity remains unverified.</p><table><caption>Half-open intervals in seconds</caption>
<thead><tr><th>Start</th><th>End</th><th>Anonymous cluster</th><th>Candidate endpoint</th><th>Reason</th></tr></thead>
<tbody>'''+cells+'''</tbody></table><p><code>None</code> means unknown.
This demonstrates association rules, not speaker-recognition accuracy.</p></html>'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True, help='new directory for synthetic results')
    args = parser.parse_args()
    turns, cues = fixture()
    rows = associate(turns, cues)
    try:
        args.output.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        parser.error('output already exists. Choose a new directory with --output')
    data = dict(schema='synthetic-endpoint-demo-v1', source='authored-fixture', turns=turns, cues=cues, results=rows)
    (args.output/'result.json').write_text(json.dumps(data, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    (args.output/'review.html').write_text(report(rows), encoding='utf-8')
    print('Created synthetic result.json and review.html')


if __name__ == '__main__':
    main()
