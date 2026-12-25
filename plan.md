# Plan — Custom Design Lab

## Decision

Build one root-level Agent Skill (`SKILL.md`) with focused, optional references and a real README. Do not add a `skills.sh.json` manifest: current Agent Skills and skills.sh documentation do not require one. Keep all work local; do not initialize Git or contact GitHub.

## Mandatory contracts

- **Activation:** respond to concrete design requests and optionally perform a read-only contextual scan when entering a project; do not treat entering a project as permission to edit.
- **Authorization:** inspection, critique, and proposals are read-only. Make only explicitly requested changes within scope. Obtain explicit approval before out-of-scope, shared/global, critical, structural, authentication/permission, or skill-self changes.
- **Learning:** distinguish developer-wide preferences, project decisions, and inferred patterns. Do not persist one-off decisions as enduring preference. Use agent memory only if actually available; otherwise make an optional project-local `knowledge/user-preferences.md` possible from a clean example.
- **Honesty:** never claim tools, persistence, synchronization, or validation that were not available and used.
- **Progressive disclosure:** keep every critical safety and operating rule in `SKILL.md`; put detailed methods in one-level local references.
- **Distribution:** root `SKILL.md` matches the repository's skill identity; recommend `npx skills add alkiory/custom-design-lab`. Do not claim remote distribution has been exercised.

## Tasks

### Phase 1 — Core skill and human onboarding

- [x] Create `SKILL.md` with valid `name`/`description`, activation contract, modes, inspection/analysis/design/implementation/validation workflow, hard authorization boundaries, learning/evolution safeguards, output contract, and local references. Read back; 56 lines, 581 words.
- [x] Create `README.md` documenting purpose, capabilities, install command, compatibility, examples, and limitations; add a concise initial `CHANGELOG.md`. Read back; both are non-placeholder.
- [x] Add the explicitly selected MIT license in `LICENSE` and declare it in `SKILL.md` and `README.md`.
- [x] Add a clear loading condition to each reference pointer and a checkable completion criterion to each execution step. Structural check passed: eight conditional pointers and six criteria; `SKILL.md` is 652 words.

### Phase 2 — Modular operating references (complete)

- [x] Create focused references for design principles; adaptive inspection/reporting; feedback and visual comments; responsive and accessibility checks; components; design systems; learning and controlled skill evolution. Read back the reference set.
- [x] Create `knowledge/user-preferences.example.md` with generic, blank/example-only categories and no invented personal details. Read back; it explicitly warns against sensitive data and false persistence claims.

### Phase 3 — Validation (complete)

- [x] Validate Agent Skills frontmatter/name constraints, local links, expected reference files, safety coverage, and final file tree. Python/PyYAML check passed; all 15 Markdown files inventoried.
- [x] Check available local validation tools. `skills` and `skills-ref` are not installed; CLI discovery was skipped. Git status is unavailable because the destination is not a Git repository.

## Phase scores (FACTS)

| Phase | Feasibility | Atomicity | Clarity | Testability | Size | Mean |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 — Core skill and onboarding | 5 | 4 | 5 | 4 | 4 | 4.40 |
| 2 — Modular references | 5 | 4 | 4 | 4 | 4 | 4.20 |
| 3 — Validation | 4 | 5 | 5 | 5 | 5 | 4.80 |

**FACTS result:** PASS (all phase means are at least 3.00).

## Verification plan

- Parse frontmatter and check mandatory fields, root directory name match, identifier grammar, and description length.
- Check each relative Markdown link resolves and each cited reference exists.
- Check core autonomy/approval, no-auto-edit, capability honesty, and preference separation are present in `SKILL.md` itself.
- Inspect the final tree and state exactly which local tools ran. There is no app build or runtime test suite for a Markdown-only deliverable.

## Constraints and known limitation

The target currently is not a Git repository; the CodeGraph initializer refused it as an unrecognized project. No Git init, remote operation, or writes outside this project are in scope. `research.md` records the evidence and FAR gate.
