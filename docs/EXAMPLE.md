# Reading the six synthetic turns

After running the [README commands](../README.md#try-it-in-two-minutes),
compare `turns` and `cues` in `demo-output/result.json`. Try predicting each
endpoint before looking at `results` or `demo-output/review.html`.

The turns do not overlap. For each turn, look for exactly one overlapping
cue that covers the whole turn. Times are in seconds. Each interval includes
its start but excludes its end: at exactly 1 second, `[0, 1)` has ended and
`[1, 2)` has begun. The two cues touch but do not compete.

| Turn | Cluster | What overlaps the turn | Endpoint | Reason |
| --- | --- | --- | --- | --- |
| `[0, 1)` | `cluster-0` | Only `endpoint-a`, for the full second. | `endpoint-a` | `authored cue covers turn` |
| `[1, 2)` | `cluster-1` | Only `endpoint-b`, starting exactly at 1. | `endpoint-b` | `authored cue covers turn` |
| `[2, 3)` | `cluster-0` | Both `endpoint-a` and `endpoint-b` cover the whole turn. Neither wins. | `null` | `competing endpoints` |
| `[3, 4)` | `cluster-1` | No cue. The previous cues end at 3 and the next starts at 4. | `null` | `missing cue` |
| `[4, 5)` | `cluster-0` | Both halves say `endpoint-a`, but the layout switches from `layout-1` to `layout-2` at 4.5. | `null` | `layout changed` |
| `[5, 6)` | `cluster-1` | `endpoint-b` starts at 5.25, leaving the first quarter second uncovered. | `null` | `partial or fragmented cue` |

An unknown endpoint appears as `null` in JSON and `None` in HTML. The turn
is still present. For example, the first match for `cluster-0` does not
break the tie at 2 seconds. A cluster is an anonymous grouping, and an
endpoint can represent a shared tile. Neither identifies a person:
`person_verified` is `false` on all six results.
