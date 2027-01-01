# Share and install Dictator Tools

Dictator Tools is distributed as a public Git repository and as a portable Agent Skill.

## Fast install — one command

Install the skill using the Skills CLI:

```bash
npx skills add DictatorEG-coder/Dictator_Tools-
```

Follow the interactive prompts and select **dictator-tools** for the portable all-purpose entry point, or choose one or more specialist skills. The CLI's supported agents and options can change; check its current help with:

```bash
npx skills --help
```

The repository keeps its skills under `.agents/skills/`. The portable entry point is:

```text
.agents/skills/dictator-tools/SKILL.md
```

## Manual install

If your agent host does not support the Skills CLI:

1. Open the `dictator-tools` skill directory in this repository.
2. Copy the complete `dictator-tools` directory into the skills directory documented by your agent host.
3. Restart or refresh the agent host if required.
4. Ask the agent to use the **dictator-tools** skill for the task.

Agent hosts use different discovery paths. Check the host's current documentation rather than assuming one universal destination.

## Use it

After installation, try:

> Use the dictator-tools skill. Inspect this repository, identify the relevant stack and constraints, then propose a SPEC and PLAN before making changes.

Or:

> Use dictator-tools to debug this issue. Inspect the code, identify the root cause, implement the smallest safe fix, run relevant tests, and report exactly what was verified.

The portable skill works on its own. Cloning the full repository gives access to all DUCS command packs, 102 specialist skills, templates, tooling evaluations, and detailed guides.

## Fork and contribute

1. Click **Fork** on GitHub.
2. Clone your fork and create a focused feature branch.
3. Make a focused change and run the documented checks.
4. Open a pull request against the upstream `main` branch.

Example:

```bash
git clone https://github.com/YOUR-USERNAME/Dictator_Tools-.git
cd Dictator_Tools-
git switch -c feature/your-change
# make and test your changes
git add .
git commit -m "Describe your change"
git push -u origin feature/your-change
```

The project is licensed under MIT. Keep the copyright and license notice in copies or substantial portions. Third-party tools, linked projects, and any separately licensed material remain subject to their own licenses; the repository's MIT license does not override those terms.

See [CONTRIBUTING.md](../CONTRIBUTING.md), [LICENSE](../LICENSE), and [Skills Catalog](SKILLS-CATALOG.md).
