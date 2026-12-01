# Contributing

You do not need an AI background. Documentation, reproducible synthetic bug
reports, tests and focused implementations are welcome.

Read the README, then choose a task in [docs/ISSUES.md](docs/ISSUES.md). For a
structural change, describe your approach on its issue before writing code.
Small documentation fixes can go straight to a PR. Keep one problem per PR.
Maintainers review scope, correctness, evidence and privacy before merging.

Run from the repository root:

```sh
python3 -m unittest discover -s tests -v
python3 -m compileall -q visual_speaker_lab.py tests
git diff --check
```

Describe the trigger, resulting behavior, checks run and limitations. Use only
authored numbers, opaque labels, generated shapes and speech-free signals in
fixtures. Include a regression for meaningful policy or algorithm changes.

Never upload recordings, screenshots from calls, transcripts, actual participant
names, cloud IDs, credentials, private paths, voiceprints, model weights or
unsanitized logs. Do not disguise a private example by renaming it; generate
new fixtures independently. No private system code, prompts, configurations or
runtime receipts belong in a PR. A maintainer should review future dependencies
and their licenses before adoption. AI-assisted contributions are welcome when
you understand and verify the change.

No telemetry, cloud processing, automatic enrollment or real meeting capture is
part of this candidate. Consent is future contributor work only; do not treat
an issue, a command-line flag or a demo run as participant permission.

Be respectful and specific. Review ideas and code without personal attacks.
Maintainers may close abusive or privacy-violating contributions.
