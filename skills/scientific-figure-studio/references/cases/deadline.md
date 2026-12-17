# Finishing earlier and meeting a deadline

Six synthetic requests share the same arrival times and deadlines under two policies. A slide says that every request finishes sooner under B. The figure lets a reader check that claim against individual requests.

![Paired deadline offsets for six synthetic requests. B misses r1 and also finishes later on r5.](deadline.svg)

The horizontal coordinate is finish time minus deadline in milliseconds. Aligning six deadlines at zero puts all the late finishes on one side. Keeping one row per request makes a later finish visible even if both policies meet the deadline.

| Request | A (ms) | B (ms) |
| --- | ---: | ---: |
| r1 | −1 | +1 |
| r2 | +3 | −1 |
| r3 | +1 | −3 |
| r4 | +1 | −2 |
| r5 | −2 | −1 |
| r6 | −1 | −1 |

B meets five deadlines and A meets three. B is later on r1 and r5. Only r1 turns a hit into a miss. Both marks for r6 have the same x coordinate, with a small vertical separation so neither hides the other.

For an 88 mm column, keep the time scale and the six IDs. An extra arrival-time axis would compete with the comparison. The full project includes the input CSV and drawing code under the deadline example.
