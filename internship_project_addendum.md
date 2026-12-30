# Internship report addendum — Task 5: Multi-Factor Sign-In Policy and Rollout

## Project overview
This project examined how a fictional bus company could introduce multi-factor authentication without unnecessarily interrupting staff. The task supplied four weeks of synthetic sign-in events, a draft seven-rule policy, staff capability information, travel approvals, legacy-protocol exceptions and a list of second-step options. The goal was to replay the policy before enforcement, identify risky events and plan a safe rollout.

## Method and tools
I used Python 3 and its standard library to parse the CSV files and implement the policy in the specified rule order. Each sign-in was evaluated as allow, ask or block, with a rule identifier and explanation. I also implemented HOTP/TOTP functions and tested them against published RFC 4226 and RFC 6238 SHA-1 test vectors. Additional tests covered clock drift, reuse of a previously accepted code and failed-attempt lockout. CSV outputs were generated for the complete replay and for successful historical sessions that the policy would block.

## Results
The baseline replay processed 10,362 sign-ins: 3,351 allow, 5,617 ask and 1,394 block. It identified 595 historically successful sessions that would be blocked under the draft. This is an operational-impact measure, not a claim that the policy is incorrect: many sessions use methods that the draft explicitly disallows for high-impact applications or rely on expired exceptions. The incident review found a concentrated burst of 336 failed attempts against GCL140 on 24 November. The source data does not show a successful login from the burst sources, so it supports a targeted attack assessment but does not prove account takeover. The review also found a `svc-backup` source-address deviation and expired legacy-protocol exceptions for `svc-scanner` and GCL088.

A scenario replay lowering the unmanaged failure threshold from 10 to 5 changed the totals to 3,351 allow, 5,614 ask and 1,397 block. It added three blocks and did not increase the number of historically successful sessions blocked.

## What went wrong and what I learned
A key challenge was separating a suspicious event from proof of compromise. A successful historical login that a stricter policy would block is not automatically a false positive. I learned to report evidence and limitations separately, preserve the rule order, and use test vectors rather than relying only on self-created examples. I also learned that MFA deployment is an operational change: shared computers, staff without smartphones, shift coverage and safe account recovery must be planned before enforcement.

## Tools, evidence and learning
The project uses Python, CSV, unit testing, policy simulation and documentation. Evidence is in `out/replay_results.csv`, `out/wrongly_blocked.csv`, `out/summary.json`, `night_of_24_november.md` and the test suite. The work connects to computer networks, operating systems and information security through authentication, access control, logging and incident response.

## Personalisation before submission
Replace the placeholders in your main college report with your real name, roll number, course, college, internship ID and dates. Add your actual GitHub URL and screenshots from your own Kali run. State which code you wrote, adapted or generated with AI assistance in accordance with your college's rules. Do not claim to have conducted a user test unless you actually did one; the staff guide still needs review by a real depot staff reader.
