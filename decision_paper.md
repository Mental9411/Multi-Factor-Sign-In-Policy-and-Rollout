# Decision paper: Multi-factor sign-in policy and rollout
**To:** Security Lead, Ghatpath Coach Lines (fictional training company)  
**Subject:** Draft 3 policy replay and staged MFA rollout  
**Decision requested:** Approve a readiness-gated pilot, not immediate company-wide enforcement.

## Executive decision
The draft policy provides a clear deny/step-up framework, but it should not be enabled company-wide until users have a usable second factor. Replay of 10,362 synthetic sign-ins produced 3,351 allow, 5,617 ask and 1,394 block decisions. It would block 595 sign-ins that historically succeeded. Those 595 are operationally important; many are not policy false positives because they use weak factors on high-impact apps or expired exceptions.

## Risk findings
The logs show a concentrated password-guessing burst against GCL140 on 24 November. There were 336 failed attempts associated with the account; rotating documentation-range sources were used. No success from those burst sources is shown. The evidence warrants containment and investigation but does not independently prove account takeover. A `svc-backup` sign-in from 203.0.113.200 differs from its approved 203.0.113.10 address. `svc-scanner` and GCL088 have expired legacy-protocol exceptions; continued use must be blocked and migrated.

## Recommended controls
Keep passkey or password-plus-app for high-impact apps, with security keys for Finance and IT. Offer security keys to depot staff who lack smartphones or use shared workstations. Use passkeys on personal phones only where users choose and can reliably use them. Based on the supplied inventory, the estimate is 81 security keys at ₹1,900 each (₹1,53,900) and 123 passkeys at ₹0; spare stock and labour are excluded. Lower the unmanaged failed-attempt threshold from 10 to 5 after testing and add alerting. Require owner approval and change records for service-account address changes.

## Rollout and stop conditions
Pilot IT in Week 1, Finance in Week 2, selected depots/call centre in Week 3, then remaining users in Week 4. Include night shifts and language-appropriate help. Stop expansion if legitimate MFA failures exceed 2% in a rolling 30-minute pilot window, a critical workflow is unavailable for 10 minutes, or compromise is suspected. Resume only after remediation and sign-off. Maintain a documented emergency path, not a broad legacy-protocol bypass.

## Recovery and governance
Lost-factor resets require independent identity verification through published channels, with two-person approval for Finance/IT. Never use date of birth, employee number, caller ID or shared facts as proof. Log the reset without recording secrets. Review help-desk demand and access outcomes daily during each wave.

## Limitations
All records are synthetic. Country labels, successful historical sign-ins and source addresses need context; a successful event that would be blocked is not automatically benign. Validate with identity-provider and endpoint telemetry before making real-world enforcement decisions.
