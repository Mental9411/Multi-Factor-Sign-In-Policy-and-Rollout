# Policy changes and replay comparison

## Baseline replay
The original draft is implemented in `mfa_policy.py` in the exact top-to-bottom order of Rules 1–7. Replay of **10,362** events produced **3,351 allow**, **5,617 ask**, and **1,394 block**.

## Proposed changes (maximum three)
1. **Tighten the unmanaged-device failure threshold from 10 to 5 failed attempts in 10 minutes.** This modestly improves response to password guessing. It must be accompanied by alerting and a clear recovery path.
2. **Keep high-impact apps fail-closed.** Finance System, Admin Portal and VPN must use passkey or password plus app. Do not introduce SMS or password-only fallback for Finance/IT. Pre-enrol users and issue security keys before enforcement.
3. **Add service-account owner and source-IP review to change control.** The `svc-backup` address change is not an exception; it must be investigated and approved through configuration management. Keep service identities non-interactive where the platform permits.

## Replay comparison: threshold 10 versus 5
| Decision | Original threshold 10 | Proposed threshold 5 | Change |
|---|---:|---:|---:|
| Allow | 3,351 | 3,351 | 0 |
| Ask | 5,617 | 5,614 | -3 |
| Block | 1,394 | 1,397 | +3 |

The stricter threshold adds three blocks and does not increase the count of successful historical sessions blocked (595 in both replays). This is a small measurable improvement in this dataset, not proof that threshold 5 is universally optimal.

## Operational-impact list
`out/replay_results.csv` records the baseline policy result for every event. `out/wrongly_blocked.csv` lists successful historical sessions the draft would block. It is an **operational-impact list**, not proof that the policy is logically wrong: many sessions use methods the policy explicitly disallows for high-impact apps or expired exceptions.

The 595 successful historical sessions that would be blocked affect 44 accounts: Head office 477, Finance 53, IT 37, and Depots 28. The largest driver is Rule 6 (556 sessions), followed by Rule 3 (28), Rule 2 (10), and Rule 4 (1). Review these with department owners before rollout; do not silently weaken the security requirements.

## Decision
Approve a monitored pilot only after enrolment readiness is measured. Do not switch all departments to enforcement on one morning.
