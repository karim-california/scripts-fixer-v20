# Root Cause Analysis (RCA) & Issue Registry

Canonical registry of active and resolved issues, investigations, and 4-part RCAs.

## Structure
- `new/`: Active or pending issues requiring investigation and RCA.
- `resolved/`: Remediated issues with grounded 4-part root causes and prevention rules.

## Invariant: 4-Part RCA
1. **What Happened?** Direct symptom, observed failure, and exit code.
2. **Where Did It Originate?** Exact relative file path, line, and commit SHA.
3. **Why Did It Occur?** Underlying mechanism and runtime condition.
4. **Why Will It Never Happen Again?** Architectural guard, linter, or test.
