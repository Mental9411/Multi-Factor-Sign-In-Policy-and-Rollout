# Night of 24 November: incident review

## What the supplied logs show
- Account repeatedly targeted: **GCL140**.
- The burst begins at 01:30 on 24 November and continues through approximately 03:53.
- There are **336 failed sign-in attempts** associated with GCL140 during the date. The source addresses rotate within the documentation-only `192.0.2.0/24` range and the device is `unknown` / unmanaged.
- The supplied dataset shows no successful sign-in from the rotating `192.0.2.x` sources in this burst. Later successful GCL140 sessions use `198.51.100.141`.
- The evidence supports a distributed password-guessing / credential-stuffing attempt against GCL140. It does **not by itself prove that the account was taken over**. Treat the account as at risk and investigate for session theft or other activity.

## What the draft policy would do
- Rule 4 blocks attempts whose country is not India unless an exact travel record matches. The attack records contain both `Other` and `India` country values.
- Rule 5 blocks unmanaged sign-ins after at least 10 failed attempts in the previous 10 minutes. Later attempts from the attack are blocked by this rule.
- Password-only access to a normal app is `ask` under Rule 7; the policy does not treat a failed password attempt as a successful MFA event.

## Immediate response
1. Contact the account owner using a known internal channel; do not use details supplied by the caller as identity proof.
2. Temporarily suspend active sessions and revoke refresh tokens; reset the password only after identity verification.
3. Review mailbox forwarding, inbox rules, OAuth grants, MFA methods, recovery changes and successful logins for GCL140.
4. Check whether any password was reused; rotate credentials on affected services.
5. Preserve sign-in, identity-provider, endpoint and help-desk logs. Escalate if evidence of successful access appears.
6. Confirm the `192.0.2.x` events are represented as synthetic/documentation addresses in this training dataset; do not scan or contact them.

## Confidence and limitation
This is an offline analysis of synthetic training records. The records identify a targeted account and suspicious burst, but cannot establish compromise without corroborating identity-provider, endpoint and session telemetry.
