# Custom Design Lab

Custom Design Lab is a portable Agent Skill for designing, inspecting, evaluating, implementing, refining, and maintaining user interfaces and design systems in the context of each project. It is not an application or a design-management service.

## Install

Install from the public GitHub repository with the skills CLI:

```sh
npx skills add alkiory/custom-design-lab
```

The repository must be available publicly for the normal unauthenticated distribution path. This local workspace has not been published or tested through a remote install.

## Capabilities

- Contextual, evidence-based interface and design-system inspection.
- Visual direction, component and token analysis, design proposals, and scoped implementation.
- Responsive, accessibility, functional, visual, and regression validation appropriate to the requested scope.
- On-demand work plus an optional read-only active-lab scan on project entry.
- Learning that distinguishes developer preferences, project-specific decisions, and tentative inferences.

## Autonomy boundary

Inspection and proposals never grant permission to modify a project. The skill changes only what the user explicitly authorizes, and does not infer consent from preferences or previous decisions. Changes to the skill itself also require explicit approval. Tool access, persistent memory, Figma annotations, and validation are agent-dependent; the skill must report actual capability rather than assume it.

## Compatibility and structure

The root `SKILL.md` follows the portable Agent Skills format. Its safety and operating rules stand alone; focused Markdown references are optional supporting detail. No agent-specific runtime, script, or `skills.sh.json` manifest is required.

```text
SKILL.md
README.md
CHANGELOG.md
references/
knowledge/user-preferences.example.md
```

Use the skill with natural-language requests, for example:

- “Review the onboarding screen and prioritize the biggest usability issues. Do not edit files.”
- “Adjust the card spacing on the settings page only; preserve the existing visual style.”
- “Compare these component tokens with the interface and identify inconsistencies.”

## Preferences example

If the active agent has no appropriate persistent memory, a user may copy [`knowledge/user-preferences.example.md`](knowledge/user-preferences.example.md) to `knowledge/user-preferences.md`. It is optional and project-local; it does not create global memory or automatic synchronization.

## Documentation

- [Agent Skills specification](https://agentskills.io/specification)
- [skills.sh CLI documentation](https://www.skills.sh/docs/cli)

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for the full text.
