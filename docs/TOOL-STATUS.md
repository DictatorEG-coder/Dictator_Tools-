# Tool Installation and Verification Status

Last updated: 2026-12-02.

This is an evidence ledger. Repository documentation does not install software on a developer device or agent host.

| Tool | Repository entry | Installed in this session/device? | Tested here? | Next action |
|---|---|---|---|---|
| Dictator Project Workflow | Included skill | Present in repository | Content reviewed | Reuse in projects |
| Dictator Security Review | Included skill | Present in repository | Content reviewed | Invoke for authorized source reviews |
| Dictator Android Hardening | Included skill | Present in repository | Content reviewed | Apply per Android/Flutter release |
| Dictator Tool Adoption | Included skill | Present in repository | Content reviewed | Use before adding external tools |
| Dictator Mobile Test Engineering | Included skill | Present in repository | Content reviewed | Apply per mobile app |
| Dictator Supply Chain Security | Included skill | Present in repository | Content reviewed | Review skills, MCPs, packages and workflows |
| Addy Osmani Agent Skills | Catalog + guide | No | Upstream setup reviewed | Select and install in target agent host |
| Superpowers | Catalog + guide | No | Official Codex marketplace path reviewed | Install through target Codex plugin browser |
| Anthropic Skills | Catalog | No | Not yet | Select individual skills and check license |
| Trail of Bits Skills | Catalog + guide | No | Official README and license reviewed | Install selected Codex marketplace plugins |
| Context7 | Catalog + MCP guide | No | Official Codex MCP example reviewed | Configure on the actual Codex host |
| Graphify | Catalog | No | Not yet | Verify runtime and trial in disposable repo |
| Floorplan | Catalog + guide | No | Upstream setup reviewed | Install plugin in supported host and test |
| Cloudflare Security Audit | Catalog + guide | No | Upstream README reviewed | Review skill source, then controlled install |
| Strix | Catalog + security boundaries | No | Not yet | Isolated lab only |
| BLA | Candidate only | No | Upstream identity unverified | Do not install pending provenance review |
| Gitleaks | Catalog | No | Not installed | Add to relevant CI after configuration review |
| Trivy | Catalog | No | Not installed | Add only for relevant dependency/container/config scans |
| Semgrep | Catalog | No | Not installed | Select language-appropriate rules |
| OSV-Scanner | Catalog | No | Not installed | Add dependency vulnerability checks |
| CodeQL | Catalog | No | Not configured | Configure per supported app repository |
| MCP Inspector | Catalog | No | Not installed | Use to inspect MCP server behavior |
| Playwright Test | Catalog + guide | No | Not installed | Web projects only |
| Playwright CLI | Catalog + guide | No | Official setup reviewed | Node.js 20+ host; web projects only |
| Maestro | Catalog + guide | No | Official Android docs reviewed | Supported desktop/CI host plus emulator/device |
| Android Lint | Catalog + guide | Not in toolkit | Not tested | Enable in Android app repositories |
| Flutter test / integration_test | Catalog + guide | Not in toolkit | Not tested | Enable in Flutter app repositories |
| Remotion | Catalog + guide | No | Upstream README reviewed | Optional; verify license eligibility |
| Lighthouse | Catalog | No | Not installed | Web projects only |
| 21st.dev Magic | Catalog | No | Not yet | Optional; web frameworks only |
| Taste Skill | Candidate + alternative | No | Exact upstream not established | Use verified design skills instead |
| Skill UI | Candidate + alternative | No | Exact upstream not established | Use design tokens and permitted visual comparisons |
| Founder Skill | Catalog | No | Not yet | Optional simulation only |
| Humanizer | Candidate + alternative | No | Exact upstream not established | Use editorial review; no install needed |
| last30days | Candidate + alternative | No | Exact upstream not established | Use dated web research |
| Claude SEO | Candidate + alternative | No | Exact upstream not established | Use Lighthouse and Search Console |
| HyperFrames | Candidate + Remotion alternative | No | Exact upstream not established | Evaluate Remotion where suitable |
| Game Studios | Candidate + Godot alternative | No | Exact upstream not established | Godot only if building a game |
| Supabase | Catalog | No | Not applicable | Adopt only if architecture requires it |
| opusplan | Catalog | No | Host/account dependent | Configure locally only if supported |

## Status vocabulary

- **Documented:** source and intended purpose are recorded.
- **Reviewed:** upstream information or source has been inspected.
- **Configured:** integration files/settings exist in a named environment.
- **Installed:** package/plugin is present in a named environment.
- **Tested:** a reproducible smoke test passed in that environment.
- **Approved:** safe and compatible for a named project and scope.

Never upgrade one status based on an assumption.
