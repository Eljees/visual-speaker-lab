# Visual Speaker Lab

Explore how anonymous audio turns might be associated with visual call endpoints,
while keeping uncertain cases unknown. The current runnable slice is a small,
offline, **synthetic timeline demonstration**, written in Python's standard library.
It does not recognize speakers, read labels, inspect video or record meetings.

## Try it in two minutes

With Python 3.11 or newer, from this directory:

```sh
python3 visual_speaker_lab.py --output demo-output
python3 -m unittest discover -s tests -v
```

Open `demo-output/review.html` in a browser. `result.json` contains the authored
inputs and results. Use a new output directory each run; existing output is refused.
There are no packages, accounts, credentials, models, downloads or network calls.

The six authored turns illustrate two clear endpoint candidates, competing
endpoints, a missing cue, a layout change and partial cue coverage. No actual
media is included or analyzed. A candidate endpoint is not a person: a room tile
can contain several people, and visual activity can disagree with audible speech.

## What a future workflow could do

1. Take an explicitly selected, locally authorized audio/video window.
2. Verify the decoded video clock against the existing anonymous audio timeline.
3. Observe visible endpoint cues across ordered frames; abstain on missing,
   ambiguous or conflicting evidence.
4. Present endpoint suggestions with evidence for human review.

Actual decoding, cue extraction, model adapters, label reading, person identity,
voice enrollment and recording authorization are future research/design work.
The demo consumes authored intervals internally and accepts no media input.
It is not a tool to operate on real meetings.

## Contribute

Small fixes and larger, bounded designs are welcome. Start with
[CONTRIBUTING.md](CONTRIBUTING.md) and the [draft task queue](docs/ISSUES.md).
The queue includes newcomer tests and documentation, generated clock-validation
fixtures, a local adapter contract, and a manual consent-gate design request.
Consent is **not implemented**. Please propose its design and implementation in
future PRs; do not infer unanimous consent from silence or start recording to
collect permission. Optional voice interaction needs a separate design.

A useful independent run and thoughtful PRs matter more than star counts.
If the project becomes useful to you, a star can help others find it; no growth
or recognition accuracy is promised.

## Related toolkit and scope

[MeetingIntel Phone Ingest](https://github.com/St-Gonne/meetingintel-phone-ingest)
is a separate public tool for phone-file intake and normalization. This repository
has no runtime dependency on it and does not change its scope. Link tools at their
explicit file boundaries rather than adding speaker processing to the intake tool.

## Evidence and license

The tests check the authored association policy and CLI behavior. They establish
neither audiovisual alignment nor recognition accuracy on real calls. There is
no real-call benchmark or proven visual recognition pipeline in this release.
See [PROVENANCE.md](PROVENANCE.md) for what is included. Code is Apache-2.0;
see [LICENSE](LICENSE). No model weights or model licenses are bundled.
