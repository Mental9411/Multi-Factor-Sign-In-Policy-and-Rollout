# Four-week MFA rollout plan

## Readiness gates
- Every affected user has a verified factor enrolled and tested on the device/workstation they actually use.
- Finance and IT have phishing-resistant security keys; no SMS fallback for privileged access.
- Depot shared-workstation workflow tested across shifts and languages.
- Help desk has trained staff, identity-proofing runbook, spare keys and escalation coverage.
- Baseline support volume and sign-in success metrics captured.

## Week 1 — IT pilot
- Enrol IT in small cohorts, then enforce security keys for Admin Portal/VPN.
- Include night shift and service-account owners.
- Stop if more than 2% of legitimate pilot sign-ins fail for MFA reasons in a rolling 30-minute window, or a critical admin workflow is unavailable for 10 minutes.

## Week 2 — Finance pilot
- Enforce security keys for Finance System and privileged VPN access.
- Daily review of blocked sessions, help-desk tickets, recovery requests and suspicious prompts.
- Stop if any finance close/payment workflow is blocked without a tested recovery path.

## Week 3 — Depot and call-centre waves
- Pilot two depots covering shared computers, no-smartphone users and at least two shifts.
- Provide security keys where phone-based passkeys are unsuitable.
- Expand only after 3 consecutive days with at least 98% successful legitimate sign-ins and no unresolved high-severity access issue.

## Week 4 — Head office and remaining depots
- Expand by location and shift, not all at once.
- Keep a staffed floor-walker/help-desk window at first login.
- Publish daily adoption and failure dashboard.

## Stop and rollback
- Stop the next wave on any suspected account takeover, widespread factor outage, or threshold breach.
- Roll back enforcement only to a documented, time-limited emergency access path approved by the security lead; never restore legacy mail protocols broadly.
- Preserve logs, identify affected users, fix root cause, retest and obtain sign-off before resuming.

## Help-desk capacity
Estimate staffing from the first pilot: tickets per 100 users per day × expected wave size. Staff the first 2 hours of each shift and maintain an escalation contact for Finance/IT. Do not invent a fixed ticket count before the pilot provides evidence.
