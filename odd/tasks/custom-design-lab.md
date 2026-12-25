# Custom Design Lab — local Agent Skill

Objective: create a portable design skill with controlled autonomy and skills.sh-ready discovery. Branch: unavailable (destination is not a Git repository). Delivery: local files only, no commits. Test runner: Markdown/frontmatter/link checks and available skills CLI.

## Specs

### S1 — Agent Skills and distribution

Implement a valid, standalone root `SKILL.md` using current Agent Skills metadata and local references. The user requires the install command exactly as supplied: `npx skills add alkiory/custom-design-lab`. Do not claim remote installation or publication. Do not make `skills.sh.json` a requirement without documented justification.

### S2 — Design lifecycle and contextual practice

Cover inspection, evaluation, proposal, ideation, visual direction, identity, Design Systems, component design, implementation, refinement, and maintenance. Begin with a broad view, deepen selectively, substantiate conclusions with evidence, and adapt validation to scope/risk. Reports combine an executive summary, available visual evidence, prioritized problems, technical references, proposals, and validation.

### S3 — Authorization and safety

Honor the exact user rule: “Inspeccionar no significa modificar.” Proposals do not authorize execution. Make only explicitly authorized changes within the requested scope. Obtain explicit approval for out-of-scope, global/shared, critical, structural, authentication/permission, and skill-self changes. Do not infer consent from preferences, patterns, or autonomous mode. Do not claim unavailable tools, persistence, synchronization, or unrun tests.

### S4 — Modes and comments

Support on-demand work and a read-only active-lab scan on project entry. Natural-language instructions are supported; comments anchored to visual elements are conditional on real tool capability.

### S5 — Learning and controlled evolution

Separate global developer preferences, project-specific decisions, and inferred patterns. Never promote a one-off decision to a lasting preference. Respect explicit instructions over inference. Use persistence only when available; otherwise an optional portable preferences file may be used. Proposals to evolve this skill include problem, evidence, change, impact, benefits, risks, and examples; group them for review; do not edit the skill without explicit approval.

### S6 — Modular references and example

Provide useful, non-placeholder methodology references and a generic `knowledge/user-preferences.example.md` without invented personal data. Main file contains critical operating and safety instructions; supporting detail is on-demand and links are local.

### S7 — Local verification and delivery

Preserve any pre-existing files; none were found. Verify structure, metadata, links, safety coverage, and distribution readiness. Report actual checks and failures. Do not initialize Git, push, publish, or alter external settings.

### S8 — License

The user explicitly selected “MIT licence”. Add the standard MIT license text as `LICENSE`, set the Agent Skills `license` metadata to `MIT`, and update the README and changelog consistently. Use the repository owner `alkiory` as the copyright notice; do not make a remote change.

### S9 — Improve skill pointers and completion criteria

The user accepted the proposal to add conditional cues to reference links and checkable completion criteria to the skill's execution steps. Keep the edit limited to those improvements and preserve the existing safety rules and scope.

## Tasks

- T1 — Create core `SKILL.md`, `README.md`, and `CHANGELOG.md` (inline; S1–S5, S7). Status: complete; readback observed.
- T2 — Create focused references and portable preference example (inline; S2, S4–S6). Status: complete; all eight reference/example files listed and read back.
- T3 — Validate metadata, links, coverage, tool availability, and final tree (inline; S1–S7). Status: complete; see L6.
- T4 — Add the requested MIT license and consistent declarations (inline; S8). Status: complete; readback and structural checks passed.
- T5 — Add conditional reference cues and step completion criteria (inline; S9). Status: complete; structural validation passed.

## Log

### L1 — Original task

The user's complete task was supplied in the attached prompt titled “Tarea: implementar Custom Design Lab en WSL2”; it is intentionally not duplicated as a local-machine path in project documentation.

### L2 — Research gate and user confirmation

Research in `research.md` verified that the destination is empty and not a Git repository; the CodeGraph initializer refused it. Current Agent Skills docs require root skill metadata and do not require `skills.sh.json`; skills.sh supports repository installation and root-level skill discovery. User confirmed the proposed root-level skill, modular references, and no manifest before planning.

### L3 — Plan and task tracking

Created `plan.md` (FACTS means: 4.40, 4.20, 4.80; all pass) and this task document before source writes. Attempted the required Engram mirror, but Engram returned `unknown_project`: `custom-design-lab` is not backed by known context in its store. Local task file remains the source; mirror is pending/unavailable.

### L4 — T1 implementation

Created and read back `SKILL.md`, `README.md`, and `CHANGELOG.md`. The skill body is 581 words and preserves the explicit authorization boundary. No runtime test suite applies to this Markdown-only task; semantic and structural validation remains in T3.

### L5 — T2 implementation

Created seven focused reference guides plus `knowledge/user-preferences.example.md`; directory inventory and sample contents were read back. The docs are non-placeholder and make actual capability and scope limits explicit. T3 now owns link/frontmatter/safety checks.

### L6 — T3 validation

The Python/PyYAML structural check passed: valid frontmatter and matching name, description constraints, SKILL.md under the recommended size, all eight required references, all local Markdown links resolved, core safety markers present, and no `skills.sh.json`. A first assertion used the wrong phrase (`do not infer permission`); the skill correctly says `Never infer permission`, so the validator was aligned to the intended requirement and rerun successfully. The skills CLI/reference validator is not installed, so CLI discovery was skipped. `git status` remains unavailable because the destination is not a Git repository. The active CodeGraph initializer also refused the non-project target. No remote actions were performed.

### L7 — User license decision

User message, verbatim: “MIT licence”. Added `LICENSE` with the MIT text and copyright notice `2026 alkiory`; set `license: MIT` in `SKILL.md`; updated the README and changelog. Readback confirmed all four artifacts agree. No commit or remote operation was performed.

### L8 — User approval

User message, verbatim: “si”. This accepted the immediately preceding proposal to improve reference loading cues and add checkable completion criteria to the execution steps. T5 tracks only that bounded update.

### L9 — T5 implementation and validation

Updated only `SKILL.md` for the requested changes. Each of its eight reference links now states when to load it; all six execution steps end with a checkable completion criterion. The structural check passed for valid metadata, all eight local reference paths, all six criteria, and a 652-word skill body. No other project file was changed for this update.
