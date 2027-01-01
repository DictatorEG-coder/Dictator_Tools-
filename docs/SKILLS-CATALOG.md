# Dictator Tools — Skills Catalog

This is the human-readable index of reusable skills in this repository. Load only the skill(s) relevant to the task; do not load the entire catalog into every prompt.

## Core workflow
| Skill | Purpose |
|---|---|
| [dictator-project-workflow](../.agents/skills/dictator-project-workflow/SKILL.md) | Inspect → plan → implement → test → security review → report. |
| [dictator-skill-router](../.agents/skills/dictator-skill-router/SKILL.md) | Select the smallest relevant set of skills. |
| [ducs-command-system](../.agents/skills/ducs-command-system/SKILL.md) | Resolve DUCS aliases and load the exact prompt. |

## Portable entry skill\n| Skill | Purpose |\n|---|---|\n| [dictator-tools](../.agents/skills/dictator-tools/SKILL.md) | Portable all-purpose engineering workflow; install and share as the toolkit entry point. |\n\n## DUCS specialist skills
| Skill | Purpose |
|---|---|
| [ducs-code-reviewer](../.agents/skills/ducs-code-reviewer/SKILL.md) | Independent code review. |
| [ducs-authorized-security-testing](../.agents/skills/ducs-authorized-security-testing/SKILL.md) | Authorized, bounded security testing. |
| [ducs-test-engineer](../.agents/skills/ducs-test-engineer/SKILL.md) | Test strategy, matrix and regression coverage. |
| [ducs-secret-guardian](../.agents/skills/ducs-secret-guardian/SKILL.md) | Secret handling and leakage prevention. |
| [ducs-model-budget-router](../.agents/skills/ducs-model-budget-router/SKILL.md) | Model/context/token efficiency. |
| [ducs-design-director](../.agents/skills/ducs-design-director/SKILL.md) | Product design direction. |
| [ducs-architecture-performance](../.agents/skills/ducs-architecture-performance/SKILL.md) | Architecture and performance. |
| [ducs-supply-chain-observability](../.agents/skills/ducs-supply-chain-observability/SKILL.md) | Supply-chain and operational visibility. |

## Security, mobile and tool governance
| Skill | Purpose |
|---|---|
| [dictator-security-review](../.agents/skills/dictator-security-review/SKILL.md) | Evidence-led application security review. |
| [dictator-supply-chain-security](../.agents/skills/dictator-supply-chain-security/SKILL.md) | Third-party skill, MCP, package and CI review. |
| [dictator-tool-adoption](../.agents/skills/dictator-tool-adoption/SKILL.md) | Safe tool selection, installation and verification. |
| [dictator-android-hardening](../.agents/skills/dictator-android-hardening/SKILL.md) | Android/Flutter release hardening. |
| [dictator-mobile-test-engineering](../.agents/skills/dictator-mobile-test-engineering/SKILL.md) | Mobile test strategy and release matrix. |

## Application engineering
| Skill | Use when |
|---|---|
| [dictator-frontend-engineering](../.agents/skills/dictator-frontend-engineering/SKILL.md) | A web frontend exists. |
| [dictator-backend-api-engineering](../.agents/skills/dictator-backend-api-engineering/SKILL.md) | APIs, backend services, webhooks or jobs are involved. |
| [dictator-database-engineering](../.agents/skills/dictator-database-engineering/SKILL.md) | Schema, query, migration, RLS or backup work is needed. |
| [dictator-web-testing](../.agents/skills/dictator-web-testing/SKILL.md) | A browser-based web UI needs automated tests. |
| [dictator-accessibility-rtl](../.agents/skills/dictator-accessibility-rtl/SKILL.md) | Accessibility, Arabic, RTL/LTR or multilingual UI matters. |
| [dictator-godot-game-development](../.agents/skills/dictator-godot-game-development/SKILL.md) | The actual project uses Godot. |
| [dictator-data-privacy](../.agents/skills/dictator-data-privacy/SKILL.md) | Personal data, analytics, sharing or retention is involved. |
| [dictator-technical-documentation](../.agents/skills/dictator-technical-documentation/SKILL.md) | Developer docs, runbooks, API docs or release notes are needed. |
| [dictator-release-engineering](../.agents/skills/dictator-release-engineering/SKILL.md) | A build or release is being prepared. |
| [dictator-incident-response](../.agents/skills/dictator-incident-response/SKILL.md) | An outage, compromise or production incident occurs. |

## How to choose
1. Start with dictator-project-workflow for meaningful engineering changes.
2. Use ducs-command-system when a reusable DUCS prompt is needed.
3. Select one or two focused skills based on the actual task and stack.
4. Add security, privacy, QA or release skills when the risk warrants them.
5. Do not load or install unrelated skills just because they exist.

## Skill quality rules
Skills must be narrow, evidence-based, stack-aware, safe by default, and testable. See [Skill Authoring Guide](SKILL-AUTHORING.md). Third-party skills are not copied into this repository unless their license explicitly permits redistribution and attribution requirements are met.


## Complete skill inventory (102 skills)

The following complete index is generated from the current `.agents/skills/*/SKILL.md` directories. Use each skill's own frontmatter description as the authoritative scope; short labels are navigation aids.

| Skill | Area |
|---|---|
| [`dictator-tools`](../.agents/skills/dictator-tools/SKILL.md) | Portable Dictator Tools entry skill |
| [`ducs-accessibility-localization-engineer`](../.agents/skills/ducs-accessibility-localization-engineer/SKILL.md) | Accessibility Localization Engineer |
| [`ducs-accessibility-specialist`](../.agents/skills/ducs-accessibility-specialist/SKILL.md) | Accessibility Specialist |
| [`ducs-agentic-ai-engineer`](../.agents/skills/ducs-agentic-ai-engineer/SKILL.md) | Agentic Ai Engineer |
| [`ducs-ai-ml-systems-engineer`](../.agents/skills/ducs-ai-ml-systems-engineer/SKILL.md) | Ai Ml Systems Engineer |
| [`ducs-api-contract-engineer`](../.agents/skills/ducs-api-contract-engineer/SKILL.md) | Api Contract Engineer |
| [`ducs-api-sdk-engineer`](../.agents/skills/ducs-api-sdk-engineer/SKILL.md) | Api Sdk Engineer |
| [`ducs-audio-dsp-engineer`](../.agents/skills/ducs-audio-dsp-engineer/SKILL.md) | Audio Dsp Engineer |
| [`ducs-automation-orchestration-engineer`](../.agents/skills/ducs-automation-orchestration-engineer/SKILL.md) | Automation Orchestration Engineer |
| [`ducs-backend-platform-engineer`](../.agents/skills/ducs-backend-platform-engineer/SKILL.md) | Backend Platform Engineer |
| [`ducs-bot-engineer`](../.agents/skills/ducs-bot-engineer/SKILL.md) | Bot Engineer |
| [`ducs-browser-extension-engineer`](../.agents/skills/ducs-browser-extension-engineer/SKILL.md) | Browser Extension Engineer |
| [`ducs-build-toolchain-engineer`](../.agents/skills/ducs-build-toolchain-engineer/SKILL.md) | Build Toolchain Engineer |
| [`ducs-cad-geometry-engineer`](../.agents/skills/ducs-cad-geometry-engineer/SKILL.md) | Cad Geometry Engineer |
| [`ducs-cloud-native-platform-engineer`](../.agents/skills/ducs-cloud-native-platform-engineer/SKILL.md) | Cloud Native Platform Engineer |
| [`ducs-commerce-platform-engineer`](../.agents/skills/ducs-commerce-platform-engineer/SKILL.md) | Commerce Platform Engineer |
| [`ducs-compiler-language-engineer`](../.agents/skills/ducs-compiler-language-engineer/SKILL.md) | Compiler Language Engineer |
| [`ducs-content-platform-engineer`](../.agents/skills/ducs-content-platform-engineer/SKILL.md) | Content Platform Engineer |
| [`ducs-creative-production-systems-engineer`](../.agents/skills/ducs-creative-production-systems-engineer/SKILL.md) | Creative Production Systems Engineer |
| [`ducs-creative-tool-ux-engineer`](../.agents/skills/ducs-creative-tool-ux-engineer/SKILL.md) | Creative Tool Ux Engineer |
| [`ducs-data-distributed-systems-architect`](../.agents/skills/ducs-data-distributed-systems-architect/SKILL.md) | Data Distributed Systems Architect |
| [`ducs-data-engineering-architect`](../.agents/skills/ducs-data-engineering-architect/SKILL.md) | Data Engineering Architect |
| [`ducs-database-storage-engineer`](../.agents/skills/ducs-database-storage-engineer/SKILL.md) | Database Storage Engineer |
| [`ducs-debugging-specialist`](../.agents/skills/ducs-debugging-specialist/SKILL.md) | Debugging Specialist |
| [`ducs-defensive-security-engineer`](../.agents/skills/ducs-defensive-security-engineer/SKILL.md) | Defensive Security Engineer |
| [`ducs-design-intelligence-director`](../.agents/skills/ducs-design-intelligence-director/SKILL.md) | Design Intelligence Director |
| [`ducs-developer-documentation-engineer`](../.agents/skills/ducs-developer-documentation-engineer/SKILL.md) | Developer Documentation Engineer |
| [`ducs-digital-twin-engineer`](../.agents/skills/ducs-digital-twin-engineer/SKILL.md) | Digital Twin Engineer |
| [`ducs-distributed-systems-engineer`](../.agents/skills/ducs-distributed-systems-engineer/SKILL.md) | Distributed Systems Engineer |
| [`ducs-document-platform-engineer`](../.agents/skills/ducs-document-platform-engineer/SKILL.md) | Document Platform Engineer |
| [`ducs-documentation-maintainer`](../.agents/skills/ducs-documentation-maintainer/SKILL.md) | Documentation Maintainer |
| [`ducs-embedded-edge-engineer`](../.agents/skills/ducs-embedded-edge-engineer/SKILL.md) | Embedded Edge Engineer |
| [`ducs-feature-management-engineer`](../.agents/skills/ducs-feature-management-engineer/SKILL.md) | Feature Management Engineer |
| [`ducs-frontend-quality-engineer`](../.agents/skills/ducs-frontend-quality-engineer/SKILL.md) | Frontend Quality Engineer |
| [`ducs-gameplay-systems-engineer`](../.agents/skills/ducs-gameplay-systems-engineer/SKILL.md) | Gameplay Systems Engineer |
| [`ducs-generative-ui-ai-runtime`](../.agents/skills/ducs-generative-ui-ai-runtime/SKILL.md) | Generative Ui Ai Runtime |
| [`ducs-geospatial-engineer`](../.agents/skills/ducs-geospatial-engineer/SKILL.md) | Geospatial Engineer |
| [`ducs-ide-tooling-engineer`](../.agents/skills/ducs-ide-tooling-engineer/SKILL.md) | Ide Tooling Engineer |
| [`ducs-identity-access-engineer`](../.agents/skills/ducs-identity-access-engineer/SKILL.md) | Identity Access Engineer |
| [`ducs-incident-operations-engineer`](../.agents/skills/ducs-incident-operations-engineer/SKILL.md) | Incident Operations Engineer |
| [`ducs-industrial-control-engineer`](../.agents/skills/ducs-industrial-control-engineer/SKILL.md) | Industrial Control Engineer |
| [`ducs-learning-platform-engineer`](../.agents/skills/ducs-learning-platform-engineer/SKILL.md) | Learning Platform Engineer |
| [`ducs-ledger-accounting-engineer`](../.agents/skills/ducs-ledger-accounting-engineer/SKILL.md) | Ledger Accounting Engineer |
| [`ducs-media-codec-streaming-engineer`](../.agents/skills/ducs-media-codec-streaming-engineer/SKILL.md) | Media Codec Streaming Engineer |
| [`ducs-media-systems-engineer`](../.agents/skills/ducs-media-systems-engineer/SKILL.md) | Media Systems Engineer |
| [`ducs-mobile-engineer`](../.agents/skills/ducs-mobile-engineer/SKILL.md) | Mobile Engineer |
| [`ducs-mobile-platform-architect`](../.agents/skills/ducs-mobile-platform-architect/SKILL.md) | Mobile Platform Architect |
| [`ducs-modernization-migration-engineer`](../.agents/skills/ducs-modernization-migration-engineer/SKILL.md) | Modernization Migration Engineer |
| [`ducs-motion-animation-engineer`](../.agents/skills/ducs-motion-animation-engineer/SKILL.md) | Motion Animation Engineer |
| [`ducs-native-desktop-experience`](../.agents/skills/ducs-native-desktop-experience/SKILL.md) | Native Desktop Experience |
| [`ducs-native-desktop-integration-engineer`](../.agents/skills/ducs-native-desktop-integration-engineer/SKILL.md) | Native Desktop Integration Engineer |
| [`ducs-network-protocol-engineer`](../.agents/skills/ducs-network-protocol-engineer/SKILL.md) | Network Protocol Engineer |
| [`ducs-notification-platform-engineer`](../.agents/skills/ducs-notification-platform-engineer/SKILL.md) | Notification Platform Engineer |
| [`ducs-offline-first-systems-engineer`](../.agents/skills/ducs-offline-first-systems-engineer/SKILL.md) | Offline First Systems Engineer |
| [`ducs-os-runtime-engineer`](../.agents/skills/ducs-os-runtime-engineer/SKILL.md) | Os Runtime Engineer |
| [`ducs-performance-optimization-engineer`](../.agents/skills/ducs-performance-optimization-engineer/SKILL.md) | Performance Optimization Engineer |
| [`ducs-plugin-platform-engineer`](../.agents/skills/ducs-plugin-platform-engineer/SKILL.md) | Plugin Platform Engineer |
| [`ducs-principal-architect`](../.agents/skills/ducs-principal-architect/SKILL.md) | Principal Architect |
| [`ducs-privacy-engineering-specialist`](../.agents/skills/ducs-privacy-engineering-specialist/SKILL.md) | Privacy Engineering Specialist |
| [`ducs-production-product-engineer`](../.agents/skills/ducs-production-product-engineer/SKILL.md) | Production Product Engineer |
| [`ducs-productivity-knowledge-engineer`](../.agents/skills/ducs-productivity-knowledge-engineer/SKILL.md) | Productivity Knowledge Engineer |
| [`ducs-real-world-interface-researcher`](../.agents/skills/ducs-real-world-interface-researcher/SKILL.md) | Real World Interface Researcher |
| [`ducs-realtime-3d-art-director`](../.agents/skills/ducs-realtime-3d-art-director/SKILL.md) | Realtime 3d Art Director |
| [`ducs-realtime-collaboration-engineer`](../.agents/skills/ducs-realtime-collaboration-engineer/SKILL.md) | Realtime Collaboration Engineer |
| [`ducs-release-distribution-engineer`](../.agents/skills/ducs-release-distribution-engineer/SKILL.md) | Release Distribution Engineer |
| [`ducs-reliability-engineer`](../.agents/skills/ducs-reliability-engineer/SKILL.md) | Reliability Engineer |
| [`ducs-rendering-gpu-engineer`](../.agents/skills/ducs-rendering-gpu-engineer/SKILL.md) | Rendering Gpu Engineer |
| [`ducs-robotics-autonomy-engineer`](../.agents/skills/ducs-robotics-autonomy-engineer/SKILL.md) | Robotics Autonomy Engineer |
| [`ducs-scientific-simulation-engineer`](../.agents/skills/ducs-scientific-simulation-engineer/SKILL.md) | Scientific Simulation Engineer |
| [`ducs-search-relevance-engineer`](../.agents/skills/ducs-search-relevance-engineer/SKILL.md) | Search Relevance Engineer |
| [`ducs-security-privacy-engineer`](../.agents/skills/ducs-security-privacy-engineer/SKILL.md) | Security Privacy Engineer |
| [`ducs-senior-software-engineer`](../.agents/skills/ducs-senior-software-engineer/SKILL.md) | Senior Software Engineer |
| [`ducs-spatial-xr-engineer`](../.agents/skills/ducs-spatial-xr-engineer/SKILL.md) | Spatial Xr Engineer |
| [`ducs-storage-lifecycle-engineer`](../.agents/skills/ducs-storage-lifecycle-engineer/SKILL.md) | Storage Lifecycle Engineer |
| [`ducs-verification-engineer`](../.agents/skills/ducs-verification-engineer/SKILL.md) | Verification Engineer |
| [`ducs-web-cloud-sre-engineer`](../.agents/skills/ducs-web-cloud-sre-engineer/SKILL.md) | Web Cloud Sre Engineer |
| [`dictator-accessibility-rtl`](../.agents/skills/dictator-accessibility-rtl/SKILL.md) | Accessibility Rtl |
| [`dictator-android-hardening`](../.agents/skills/dictator-android-hardening/SKILL.md) | Android Hardening |
| [`dictator-backend-api-engineering`](../.agents/skills/dictator-backend-api-engineering/SKILL.md) | Backend Api Engineering |
| [`dictator-data-privacy`](../.agents/skills/dictator-data-privacy/SKILL.md) | Data Privacy |
| [`dictator-database-engineering`](../.agents/skills/dictator-database-engineering/SKILL.md) | Database Engineering |
| [`dictator-frontend-engineering`](../.agents/skills/dictator-frontend-engineering/SKILL.md) | Frontend Engineering |
| [`dictator-godot-game-development`](../.agents/skills/dictator-godot-game-development/SKILL.md) | Godot Game Development |
| [`dictator-incident-response`](../.agents/skills/dictator-incident-response/SKILL.md) | Incident Response |
| [`dictator-mobile-test-engineering`](../.agents/skills/dictator-mobile-test-engineering/SKILL.md) | Mobile Test Engineering |
| [`dictator-project-workflow`](../.agents/skills/dictator-project-workflow/SKILL.md) | Project Workflow |
| [`dictator-release-engineering`](../.agents/skills/dictator-release-engineering/SKILL.md) | Release Engineering |
| [`dictator-security-review`](../.agents/skills/dictator-security-review/SKILL.md) | Security Review |
| [`dictator-skill-router`](../.agents/skills/dictator-skill-router/SKILL.md) | Skill Router |
| [`dictator-supply-chain-security`](../.agents/skills/dictator-supply-chain-security/SKILL.md) | Supply Chain Security |
| [`dictator-technical-documentation`](../.agents/skills/dictator-technical-documentation/SKILL.md) | Technical Documentation |
| [`dictator-tool-adoption`](../.agents/skills/dictator-tool-adoption/SKILL.md) | Tool Adoption |
| [`dictator-web-testing`](../.agents/skills/dictator-web-testing/SKILL.md) | Web Testing |
| [`ducs-architecture-performance`](../.agents/skills/ducs-architecture-performance/SKILL.md) | Architecture Performance |
| [`ducs-authorized-security-testing`](../.agents/skills/ducs-authorized-security-testing/SKILL.md) | Authorized Security Testing |
| [`ducs-code-reviewer`](../.agents/skills/ducs-code-reviewer/SKILL.md) | Code Reviewer |
| [`ducs-command-system`](../.agents/skills/ducs-command-system/SKILL.md) | Command System |
| [`ducs-design-director`](../.agents/skills/ducs-design-director/SKILL.md) | Design Director |
| [`ducs-model-budget-router`](../.agents/skills/ducs-model-budget-router/SKILL.md) | Model Budget Router |
| [`ducs-secret-guardian`](../.agents/skills/ducs-secret-guardian/SKILL.md) | Secret Guardian |
| [`ducs-supply-chain-observability`](../.agents/skills/ducs-supply-chain-observability/SKILL.md) | Supply Chain Observability |
| [`ducs-test-engineer`](../.agents/skills/ducs-test-engineer/SKILL.md) | Test Engineer |
