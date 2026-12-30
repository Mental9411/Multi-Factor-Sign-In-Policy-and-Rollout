# Help-desk script: lost or replaced phone / second-factor reset

## Never use as proof
Do not accept date of birth, employee number, manager name, home address, caller ID, or information visible on a staff badge as identity proof. Do not ask the caller to read out a one-time code or password.

## Verify identity
1. Ask the caller to end the call and contact the help desk using the published internal number or in-person desk.
2. Open the employee record from the trusted directory, not from caller-provided details.
3. Require the organisation's approved identity-proofing process: in-person photo-ID check by an authorised staff member, or a pre-enrolled cryptographic recovery method. For remote staff, use the documented video/manager-assisted process with independent callback to a known number.
4. For privileged Finance/IT users, require two-person approval and security-lead notification.
5. If identity cannot be verified, say no and escalate. Do not bypass the control due to urgency.

## Reset workflow
- Record ticket ID, verifier identity, approval, time, affected factor and reason; never record secrets or codes.
- Revoke lost-device sessions and remove the lost factor after verification.
- Issue a temporary, single-use enrolment path with short expiry; require immediate new factor enrolment.
- For security keys, invalidate the lost key and issue a replacement. Keep a second key under the approved recovery policy.
- Notify the user through a known channel and alert security for suspicious or repeated reset requests.

## Suggested wording
"I can help, but I cannot reset a sign-in factor until we verify your identity through our approved process. Please call the published help-desk number or visit the desk. We will never ask you to tell us your password or one-time code."
