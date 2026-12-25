# Research — Custom Design Lab

## Objective

Materialize a portable, autonomous-by-authorization design skill in this repository, with modular references and a repository layout suitable for Agent Skills and skills.sh.

## Verified repository state

- The destination contains no project files; only empty sandbox-provided `.agents`, `.aws`, `.codex`, and `.git` directories were visible.
- `git rev-parse --show-toplevel` and `git status --short --branch` both report that this destination is not a Git repository. No Git operation has been performed.
- The CodeGraph initializer refused the destination because it is not a recognized project. No CodeGraph index was created.
- No existing project content was overwritten.

## Verified standards and distribution facts

- Agent Skills requires a skill directory with `SKILL.md`; YAML frontmatter must include `name` and `description`. `name` is lowercase alphanumeric/hyphen, 1–64 characters, must match the parent directory, and cannot contain consecutive or boundary hyphens. `description` is nonempty and at most 1024 characters.
- `references/` is optional and intended for focused on-demand documentation. The specification recommends keeping the main file under 500 lines and references one level deep.
- The specification names no `skills.sh.json` requirement. Do not add one without a supported use case.
- skills.sh documents `npx skills add <owner/repo>` as the normal Git repository install flow. The repository is currently not a Git checkout locally, so the exact public-repository install command cannot be exercised against this local state.
- Sources: [Agent Skills specification](https://agentskills.io/specification), [skills.sh CLI reference](https://www.skills.sh/docs/cli).

## Scope and constraints

- Keep `SKILL.md` independently usable; references are optional detail, not prerequisites for critical autonomy or safety rules.
- Preserve the user's explicit boundaries: inspection and proposals never grant execution authorization; do not infer authorization; do not self-edit the skill; do not claim capabilities, persistent memory, or synchronization that the active agent lacks.
- Keep the requested implementation local. No remote GitHub operation, publishing, visibility change, or commit is authorized.
- Use a portable preferences example only; do not invent personal data.

## Proposed implementation direction

- Make the repository root itself the Agent Skill directory, with `name: custom-design-lab` matching the repository directory.
- Add a concise, standalone `SKILL.md`, `README.md`, `CHANGELOG.md`, focused files in `references/`, and `knowledge/user-preferences.example.md`.
- Omit `skills.sh.json`: current documented installation is repository-based and the Agent Skills specification does not require that manifest.
- Validate frontmatter, required naming constraints, local Markdown links, reference completeness, and the final tree. Report Git status as unavailable until the directory is initialized by an authorized human.

## FAR validation

| Dimension | Score | Evidence |
| --- | ---: | --- |
| Factual | 5 | Destination inspection, Git checks, CodeGraph refusal, and current primary documentation were checked. |
| Actionable | 4 | Root-skill layout and verification boundaries are clear; implementation detail belongs in Plan. |
| Relevant | 5 | Findings are limited to local materialization, standards, and distribution readiness. |

**FAR result:** PASS (all dimensions meet their thresholds).

## Open limitation

The destination is not a Git repository, and the installed CodeGraph initializer requires a recognized project. This does not prevent writing local files, but means repository history/status and CodeGraph-based mapping cannot be verified without a human-authorized local Git initialization.
