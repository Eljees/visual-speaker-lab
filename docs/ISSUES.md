# Contributor task queue

These are draft issue bodies for a future public repository. None has been
posted. Proposed labels need to be created/applied by a maintainer. Small PRs
are welcome; structural work begins with a short design on the issue. All
verification below uses authored fixtures only.

## 1. Document the six synthetic timeline outcomes

Suggested labels: `good first issue`, `documentation`.

Problem: the HTML output shows reasons, but readers need a worked explanation
of why a visually plausible cue can still produce unknown.

Change README.md or add docs/EXAMPLE.md. Walk through the six fixture turns,
including the half-open boundary at 1 second, missing evidence, competing
endpoints, layout change and partial coverage. Explain that neither an endpoint
nor an anonymous cluster establishes person identity.

Acceptance: a newcomer can run the two README commands and predict all six
results. Link from README; use only existing opaque identifiers. No algorithm,
media, dependency or consent implementation changes. Check links and run
`python3 -m unittest discover -s tests -v` and `git diff --check`.

## 2. Add order-invariance and duplicate-cue regressions

Suggested labels: `good first issue`, `tests`.

Problem: visual observation order must not create a supported endpoint.

Add focused tests in tests/test_association.py showing that reversing cues
preserves per-turn results, and two identical cue intervals conservatively
abstain as fragmented evidence. Show these are intentional current policies;
open a separate design issue if deduplication is preferable. Also check that
an empty cue list preserves every anonymous turn with an unknown endpoint.

Acceptance: tests fail if cue order picks a winner, duplicates imply confidence,
or missing evidence drops a turn. No changes to association policy or dependency
set. Run `python3 -m unittest discover -s tests -v` and `git diff --check`.

## 3. Design and build a generated audiovisual clock fixture

Suggested labels: `help wanted`, `enhancement`, `design needed`.

Problem: authored common-clock intervals cannot demonstrate that decoded video
and audio timestamps correspond. Clock errors can make a plausible association
wrong.

Propose a small optional fixture generator and decoder test under a new
experiments/clock/ directory. Generate shapes with independently scheduled
visual markers and speech-free audio clicks. Read actual decoded presentation
timestamps and compare against the generation schedule at both ends. Keep
fixture truth separate from the decoder under test. Start with one segment and
one explicitly documented codec/container; unsupported inputs must stop.

Acceptance: a reproducible generated case passes a predeclared timing tolerance;
shifted, drifting, missing-frame and ambiguous repeated-signal cases fail. Store
no binary fixtures in Git: generate them in a temporary directory. Specify tool
versions, licensing, subprocess deadlines, cleanup and any platform limitations.
Design review precedes implementation; do not add FFmpeg as a required dependency
of the standard-library demo. Run the base suite plus a documented optional
fixture command. No real clips, capture, models, names or production integration.

## 4. Define a local visual-observation adapter contract

Suggested labels: `help wanted`, `architecture`, `design needed`.

Problem: a future cue extractor needs a narrow boundary between observations
and association policy. A model's text must not supply identity or invent timing.

Propose an optional adapter interface taking ordered generated frames with
caller-owned timestamps and layout epochs, returning endpoint cue candidates
with exact supporting frame references and uncertainty. Add a deterministic fake
adapter first. Explain target versus context frames, validation, abstention,
exactly bounded retries, worker timeout/cancellation and cleanup. Preserve input
anonymous turns and prohibit model-created timestamps or person confirmation.

Acceptance: stubbed invalid JSON/fields, unknown frame IDs, context-only support,
timeout, cancellation, layout change and competing candidates remain unknown or
fail explicitly without dropping turns. No network access, actual model download,
weights, new server, biometric store or real media in this issue. Base demo stays
standard-library-only. Submit design before a bounded fake-adapter PR; a real
local model would need its own dependency/license and runtime review.

## 5. Propose and implement a practical manual consent gate

Suggested labels: `help wanted`, `design needed`, `privacy`.

**Contributor request only. No consent gate exists in this candidate.** Please
propose the design first and implement an agreed version in a future PR. This
issue makes no claim about legal sufficiency in any jurisdiction.

Desired practical flow: the operator asks every participant, explains the
specific recording/visual processing purpose, and clicks an explicit confirmation
only after all participants have affirmatively agreed. Design the button wording,
summary, cancel path and local state transitions. An operator assertion must be
labeled as such; it is not independent proof of each participant's answer.

The design and future tests must cover:

- **Before confirmation:** capture and processing cannot start. Unknown answers,
  silence and an absent participant are not unanimous consent. Do not record or
  store audio/video in order to collect permission.
- **Decline/unknown:** stay blocked with a clear cancel or non-recorded alternative;
  the operator cannot convert an uncertain answer into approval by default.
- **Late join or roster change:** pause or block new capture/processing, invalidate
  the old assertion for the changed group, and require renewed explicit consent.
  Explain roster visibility limits and the operator's responsibility for unnoticed
  room participants; do not claim automatic detection is complete.
- **Revocation:** stop new capture/processing promptly, invalidate permission and
  describe handling of already-created derived data. Separate deletion/retention
  choices and participant-request handling need explicit product decisions.
- **Minimal local record:** propose a small local, non-cloud assertion record
  (purpose/version, time, opaque session/roster revision, scope, operator assertion
  and revocation state). Explain retention, expiry, deletion and restart behavior.
  Do not store participant names, voice clips, transcripts, biometrics or an audio
  recording of permission. Keep record contents out of telemetry and public logs.
- **Failure cases:** crash, restart, stale confirmation, participant change and
  unavailable storage must not silently resume an approved session.

Optional **voice interaction** is a separate design proposal. Compare an operator
voice shortcut with typed/clicked controls; describe whether microphone access,
buffering or any processing would occur and how that activity is authorized
before it begins. Do not assume pre-consent audio capture/storage. Do not infer
unanimous agreement automatically from recognized words, speaker labels or lack
of objections. Manual explicit confirmation remains necessary unless a separately
reviewed design deliberately establishes another trustworthy process.

Acceptance: submit screen/CLI flow, state table and failure-case matrix first;
then a future PR with synthetic fake capture/processing callbacks proving zero
work before confirmation and prompt stop/invalidation on roster change or
revocation. No real participants, capture engine, external service or recording
is required to design or test the gate. Adding it does not establish speaker
recognition accuracy or authorize biometric retention.
