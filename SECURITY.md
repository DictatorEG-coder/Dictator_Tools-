# Security policy

## Scope
This policy applies to Dictator project source code and infrastructure that the project owner controls or has explicitly authorized the team to assess.

## Reporting
Do not publish credentials, exploit details affecting users, or personal data in public issues. Report suspected vulnerabilities privately to the repository owner.

## Testing rules
- Use isolated development or staging environments and synthetic data.
- Obtain explicit authorization before dynamic scanning or penetration testing.
- Never run destructive tests, credential attacks, or load tests against production.
- Treat automated scanner output as leads until reproduced and confirmed.
- Document affected component, evidence, impact, severity rationale, and tested remediation.

## Secret handling
Never commit secrets. Revoke and rotate any credential accidentally exposed in repository history.
