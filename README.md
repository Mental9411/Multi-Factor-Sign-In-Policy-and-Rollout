# MFA Sign-In Policy & Rollout Simulator

A defensive **Identity and Access Management (IAM)** project that replays sign-in events against an ordered MFA policy, evaluates operational impact, and demonstrates HOTP/TOTP verification with replay protection and rate limiting.

Built for the Torodo Cyber Security Task 5 exercise using synthetic training records. The project runs locally and does not connect to external authentication services.

<p>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Domain-IAM%20%7C%20MFA-6C63FF" alt="IAM and MFA">
  <img src="https://img.shields.io/badge/Environment-Kali%20Linux-informational" alt="Kali Linux">
  <img src="https://img.shields.io/badge/Data-Synthetic-success" alt="Synthetic data">
</p>

---

## Contents

- [Project overview](#project-overview)
- [Features](#features)
- [Policy simulation](#policy-simulation)
- [Quick start on Kali Linux](#quick-start-on-kali-linux)
- [Run the baseline policy](#run-the-baseline-policy)
- [Run the threshold-5 scenario](#run-the-threshold-5-scenario)
- [TOTP and HOTP lab](#totp-and-hotp-lab)
- [Generated outputs](#generated-outputs)
- [Repository structure](#repository-structure)
- [Tests and validation](#tests-and-validation)
- [Security considerations and limitations](#security-considerations-and-limitations)
- [GitHub submission](#github-submission)

## Project overview

Multi-factor authentication reduces the risk of account compromise by requiring an additional verification step during sign-in. However, an MFA policy must balance security, usability, and operational impact.

This project simulates a proposed sign-in policy against the supplied historical event data. It records a decision for each event, identifies historical sessions that would be blocked, and provides supporting material for a controlled MFA rollout.

The project also includes a small HOTP/TOTP demonstration verifier. It is intended for learning and testing protocol behaviour, not for production authentication.

## Features

- Replays supplied sign-in events against the seven ordered rules in `sign_in_policy.md`.
- Produces an `allow`, `ask`, or `block` decision for each event, including the matched rule ID and reason.
- Identifies successful historical sessions that the policy would block, helping assess rollout impact.
- Compares the baseline failed-attempt threshold with an alternative threshold-5 scenario.
- Implements HOTP and TOTP primitives.
- Demonstrates an RFC 6238-style TOTP verifier with time-window handling, replay rejection, and rate limiting.
- Includes unit tests using RFC 4226 HOTP and RFC 6238 SHA-1 test vectors.
- Provides incident-review notes, second-factor options, rollout planning, help-desk recovery guidance, a staff guide, a decision paper, and an internship project addendum.

## Policy simulation

The baseline simulation applies the seven ordered rules defined in `sign_in_policy.md`.

Each event receives one of three decisions:

| Decision | Meaning |
|---|---|
| `allow` | The event is allowed by the evaluated policy. |
| `ask` | The event requires an additional verification step. |
| `block` | The event is blocked by the evaluated policy. |

The output records the decision, the rule responsible, and an explanation. Review the policy file for the exact conditions and rule order; rule order is part of the policy logic.

### Operational-impact interpretation

`out/wrongly_blocked.csv` contains successful historical sessions that the simulated policy would block. This is an operational-impact review list. It does **not** prove that those sessions were false positives, benign, or malicious. Each case needs contextual review before a real rollout decision.

## Quick start on Kali Linux

### 1. Install the required system tools

```bash
sudo apt update
sudo apt install -y python3 python3-venv unzip
```

### 2. Extract the project

If the ZIP is in `~/Downloads`:

```bash
cd ~/Downloads
unzip torodo-cyber-security-task-5-complete.zip
cd torodo-cyber-security-task-5
```

If your extracted folder has a different name, `cd` into the directory that contains `mfa_policy.py`.

### 3. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Run the unit tests

```bash
python -m unittest discover -v
```

### 5. Generate the baseline outputs

```bash
python mfa_policy.py --data . --out out
```

### 6. Run the project checker

```bash
python check_project.py
```

No third-party Python packages are required.

## Run the baseline policy

The baseline policy uses the task's configured **10-failure threshold**.

From the project root, with the virtual environment activated:

```bash
python mfa_policy.py --data . --out out
```

The command reads the supplied local data and writes the baseline simulation results to `out/`.

## Run the threshold-5 scenario

To evaluate a scenario using a failed-attempt threshold of five:

```bash
python mfa_policy.py --data . --out out_threshold5 --failed-threshold 5
```

The `--failed-threshold` argument changes the threshold used by Rule 5 only. The remaining policy rules are unchanged.

The alternative run writes its results to `out_threshold5/`, keeping them separate from the baseline output.

## TOTP and HOTP lab

The `mfa_policy.py` module exposes:

- `hotp` — an implementation of the HMAC-based one-time password primitive.
- `totp` — a time-based one-time password derived from the HOTP construction.
- `TOTPVerifier` — a demonstration verifier with clock-window acceptance, replay rejection, and rate limiting.

The unit tests include RFC 4226 HOTP and RFC 6238 SHA-1 test vectors, as well as checks for time-window acceptance, replay rejection, and rate limiting.

### Important implementation boundary

This is an educational verifier, not a production MFA service. A production deployment requires, at minimum:

- Encrypted secret storage and controlled key access.
- Secure user enrolment and factor binding.
- Durable replay state shared across application instances.
- Audit logging and security monitoring.
- Rate limiting enforced at the identity-provider or authentication-service boundary.
- Secure recovery and account-recovery procedures.
- An independently reviewed cryptographic and application-security design.

Do not use the demonstration verifier to protect real accounts.

## Generated outputs

| Path | Description |
|---|---|
| `out/replay_results.csv` | Per-event decisions for all 10,362 supplied events, including rule ID and reason |
| `out/wrongly_blocked.csv` | Successful historical sessions that the simulated policy would block; requires operational review |
| `out/summary.json` | Overall and department-level simulation totals |
| `out/threshold_comparison.json` | Comparison of baseline and threshold-5 scenario results |
| `out_threshold5/` | Outputs generated by the alternative threshold-5 run |
| `findings.csv` | Prioritised findings for investigation |
| `cost_summary.md` | Second-factor headcount and estimated hardware cost |

Additional planning and communication deliverables include:

- `night_of_24_november.md` — incident review material.
- `policy_changes.md` — proposed policy changes.
- `second_step_plan.csv` — second-factor planning data.
- `rollout_plan.md` — rollout plan.
- `help_desk_script.md` — help-desk recovery script.
- `staff_guide.pdf` — staff-facing guide.
- `decision_paper.pdf` — decision paper.
- `internship_project_addendum.md` — Task 5 internship project addendum.
- `presentation.pptx` — Task 5 project presentation.

## Repository structure

```text
.
├── mfa_policy.py                  # Policy replay and HOTP/TOTP demonstration
├── test_mfa_policy.py             # Unit tests
├── check_project.py               # Project validation script
├── sign_in_policy.md              # Seven ordered sign-in policy rules
├── sign_ins.csv                   # Synthetic sign-in events
├── people.csv                     # Synthetic people data
├── exceptions.csv                 # Policy exception data
├── travel.csv                     # Travel context data
├── second_step_options.csv        # Second-factor options
├── out/                           # Baseline generated results
├── out_threshold5/                # Alternative threshold-5 results
├── findings.csv                   # Prioritised investigation findings
├── night_of_24_november.md        # Incident review material
├── policy_changes.md              # Policy change proposals
├── second_step_plan.csv           # Second-factor plan
├── rollout_plan.md                # Rollout plan
├── help_desk_script.md            # Help-desk recovery guidance
├── staff_guide.pdf                # Staff guide
├── decision_paper.pdf             # Decision paper
├── internship_project_addendum.md # Internship project addendum
└── presentation.pptx              # Project presentation
```

## Tests and validation

Run the unit tests:

```bash
python -m unittest discover -v
```

Run the project validation script:

```bash
python check_project.py
```

Run both after making changes to the policy, code, or input data. Then regenerate the baseline and alternative scenario outputs as needed.

The project README does not state a fixed test count or checker-pass count. Use the results printed by your local commands as the authoritative validation for your checkout.

## Security considerations and limitations

- **Synthetic data:** The company and training records are fictional. IP ranges are included for documentation and simulation only.
- **Offline simulation:** The project does not connect to external services, scan systems, or authenticate to any identity provider.
- **Not an authentication server:** Replaying historical events is not equivalent to enforcing an MFA policy in a live environment.
- **Not proof of compromise:** A session that would be blocked by the simulated policy is not automatically malicious or benign.
- **Human review required:** Assess operational impact and exceptions before making policy decisions.
- **No production secrets:** Do not place real MFA seeds, passwords, recovery codes, or personal account data in the repository.
- **Internship material:** The project addendum is specific to Task 5. Merge it into your actual internship report only after adding accurate personal and course details. The presentation covers this project and should not be represented as a summary of unrelated projects.

## GitHub submission

Create a public repository if public submission is required. From the project directory:

```bash
git init
git add .
git commit -m "Complete Torodo Task 5 MFA policy project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/torodo-task-5.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username and use the repository URL you actually created.

Before submitting:

- [ ] The repository contains the source code and supplied synthetic data.
- [ ] `python -m unittest discover -v` completes successfully.
- [ ] `python mfa_policy.py --data . --out out` generates baseline outputs.
- [ ] `python check_project.py` completes successfully.
- [ ] The threshold-5 scenario is generated separately if required.
- [ ] Reports and project documentation are included.
- [ ] No real credentials, MFA secrets, or confidential records are committed.
- [ ] The public repository URL opens in a private/incognito browser window.

---

## Project information

**Torodo Cyber Security — Task 5: MFA Sign-In Policy and Rollout**

This project demonstrates defensive IAM concepts including ordered sign-in policy evaluation, MFA decision simulation, operational-impact analysis, HOTP/TOTP fundamentals, replay prevention, rate limiting, and rollout planning.

*Educational project using synthetic training records. It is not a production MFA service or a substitute for an independently reviewed identity-security implementation.*
#   M u l t i - F a c t o r - S i g n - I n - P o l i c y - a n d - R o l l o u t  
 