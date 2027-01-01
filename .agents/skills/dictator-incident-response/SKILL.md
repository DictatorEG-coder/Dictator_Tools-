---
name: dictator-incident-response
description: Triage production incidents, contain impact, preserve evidence, coordinate recovery and produce blameless post-incident reviews.
---

# Dictator Incident Response

Use for outages, data exposure, unexpected costs, broken releases, abuse or suspected compromise.

## First response
1. Establish incident commander/owner, severity, affected services and communication channel.
2. Record a timestamped factual timeline; distinguish observed facts from hypotheses.
3. Assess user impact, data exposure, security implications and ongoing risk.
4. Preserve relevant logs and artifacts with access controls; redact credentials and personal data.
5. Contain safely: pause risky jobs, disable compromised credentials, restrict access or roll back only with owner authorization and an understood impact.

## Investigation
- Check recent deploys, configuration changes, provider status, logs, metrics and traces.
- Form testable hypotheses; change one variable at a time where possible.
- Avoid destructive debugging and do not erase evidence.
- Escalate suspected credential compromise to provider-side revocation/rotation.
- Communicate confirmed impact without speculation or unsupported reassurance.

## Recovery
Verify service health, data integrity, background jobs, queues, auth and user-facing flows. Monitor for recurrence.

## Post-incident
Write a blameless review with impact, timeline, root cause (or unknowns), contributing factors, detection gaps, corrective actions, owners and due dates. Separate completed remediation from proposed work.
