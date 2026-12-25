# Custom Design Lab

Custom Design Lab is a portable Agent Skill for designing, inspecting, evaluating, implementing, refining, and maintaining user interfaces and design systems in the context of each project. It is not an application or a design-management service.

## What's New

**Version 0.2.0.** GitHub Actions now creates a GitHub Release for each valid stable version tag, using a shared notes template and the matching dated changelog entry. See the [changelog](CHANGELOG.md).

## Install

Install from the public GitHub repository with the skills CLI:

```sh
npx skills add alkiory/custom-design-lab
```

The repository is publicly available for the normal unauthenticated distribution path. Remote installation has not been tested end to end.

## Versioning and releases

Every change or improvement is recorded in `CHANGELOG.md` and receives a new version following [Semantic Versioning](https://semver.org/): PATCH for compatible fixes or refinements, MINOR for compatible additions, and MAJOR for breaking changes. While the major version is `0`, breaking changes increment MINOR because the public contract is still in initial development. Each formal release is an immutable Git tag in the form `vMAJOR.MINOR.PATCH` with matching GitHub release notes.

### Create a release

1. Update the version in the root skill metadata and add a dated entry for that exact version in `CHANGELOG.md`.
2. Run the release-note renderer tests with `python3 -m unittest discover -s tests -v`.
3. Push a stable tag such as `v0.2.0`. The release workflow validates the tag and matching changelog entry, renders `.github/release-notes-template.md`, then creates a release titled `Custom Design Lab v0.2.0` with the rendered description.

The workflow grants only `contents: write` to the release job and supplies GitHub's workflow token only to the publishing step. Repository settings must allow Actions to use a write-enabled `GITHUB_TOKEN`.

## Capabilities

- Contextual, evidence-based interface and design-system inspection.
- Visual direction, component and token analysis, design proposals, and scoped implementation.
- Responsive, accessibility, functional, visual, and regression validation appropriate to the requested scope.
- On-demand work plus an optional read-only active-lab scan on project entry.
- Learning that distinguishes developer preferences, project-specific decisions, and tentative inferences.

## Autonomy boundary

Inspection and proposals never grant permission to modify a project. The skill changes only what the user explicitly authorizes, and does not infer consent from preferences or previous decisions. Changes to the skill itself also require explicit approval. Tool access, persistent memory, Figma annotations, and validation are agent-dependent; the skill must report actual capability rather than assume it.

## Compatibility and structure

The root `SKILL.md` follows the portable Agent Skills format. Its safety and operating rules stand alone; focused Markdown references are optional supporting detail. No agent-specific runtime or `skills.sh.json` manifest is required to use the skill. The release script is only for maintainers.

```text
SKILL.md
README.md
CHANGELOG.md
.github/workflows/release.yml
.github/release-notes-template.md
scripts/render_release_notes.py
tests/test_render_release_notes.py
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
