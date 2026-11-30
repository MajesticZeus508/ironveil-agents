# Dev redeploy after reported platform vulnerability fix

Operator requested another normal rebuild after reporting that the vulnerability
issue should be fixed. Dev preflight passed; all preceding versions were inactive.
No source changes, new uploads, security exceptions or old-image reactivation.

Profile `scalegov-dev`; tenant `69dfa4b844ff488d98b2674f`.

| Agent ID | Published version | Deployment ID | Retained source |
|---|---|---|---|
| `7f244b84-ff27-43b0-a629-99a76791373a` | 0.1.39 | `d1d2bab3-d45c-47a8-bfcc-21eda568c36e` | `a76e02f4-82ed-4144-8841-7c72f6a8eb28` |
| `e8dc7ffc-c6d5-4920-9c12-a25e797835d8` | 0.1.8 | `dd65ad61-c3d1-423c-bcc9-903e2f9ac929` | `ac7f2558-6581-408b-86e0-bf5f9fb1be55` |
| `2cf86942-3a14-40e4-95e5-4a90e752b259` | 0.1.13 | `68c5d01c-8135-47d6-a1e2-3d906e5b2ca4` | `2b34dedb-4ea4-42a2-8fdd-4e4589581013` |

Three publish requests accepted, once each. Existing descriptions, SGP v8,
six routes, model credential injection and metadata preserved through API fallback.
Entry source includes the compact findings/actions dashboard. Prior local managed
verification: 102 Triage plus 20 Recommendation tests passed; no code changed here.
Activation and smoke-test results pending. Active/compromised=false is not proof
of independently verified CVE remediation or survival of future scheduled scans.
