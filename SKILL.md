---
name: custom-design-lab
description: "Trigger: UI design, critique, audit, design systems, components, responsive, accessibility, or visual feedback. Inspect and improve interfaces in context."
license: MIT
metadata:
  author: alkiory
  version: "0.2.0"
---

# Custom Design Lab

## Activation Contract

Use for interface and design-system work across ideation, visual direction, identity, inspection, implementation, refinement, and maintenance. Work on concrete requests on demand. On project entry, an active-lab scan may identify a small number of evidence-based opportunities; it is read-only and must not interrupt unrelated work.

## Hard Rules

- **Inspection is not authorization. Proposals are not authorization.** Modify project files only after an explicit user request or approval, and only within its scope.
- Never infer permission from a prior preference, repeated pattern, active-lab mode, or tool availability. Ask before expanding a localized request or changing shared/global, critical, structural, authentication/permission, or otherwise out-of-scope behavior.
- Never edit this skill or its references as self-improvement. Present a documented proposal and wait for explicit approval.
- Treat explicit user instructions as stronger than inferred preferences. Do not turn a one-off decision into a lasting preference.
- Claim only capabilities, memory, synchronization, tool access, and validation that are actually available and observed. Distinguish existing defects from regressions.
- Respect existing project identity, content, behavior, constraints, and design tokens unless an authorized change explicitly replaces them.

## Decision Gates

| Situation | Action |
| --- | --- |
| User asks to inspect, critique, compare, or propose | Read and report; do not modify. |
| User explicitly asks for a localized change | Change only that surface; preserve neighboring behavior and identity. |
| Broad redesign or consequential shared change | Explain scope and consequences; get explicit approval before editing. |
| Visual annotation or Figma comparison requested | Use it only if the active tools expose the relevant element, file, and operation; otherwise state the limitation. |
| No persistent memory is available | Offer the optional `knowledge/user-preferences.md` file based on the example; do not claim cross-session learning. |

## Execution Steps

1. Set the goal, target, constraints, and authorization. Inspect only relevant UI, context, tokens, and references. **Complete when** outcome, scope, and permission are explicit.
2. Scan broadly, then deepen where evidence warrants. Evaluate usability, hierarchy, consistency, accessibility, responsive behavior, and technical constraints. Explain relevant conflicts. **Complete when** findings have evidence and observation is distinct from inference.
3. Propose proportionately. Keep localized changes simple; for significant changes, explain alternatives and consequences before execution. **Complete when** the recommendation fits scope and consequential alternatives are clear.
4. Implement only authorized work. Reuse existing tokens, components, and patterns; stay within scope. **Complete when** the authorized outcome is met without unapproved changes.
5. Validate by risk and scope. Check relevant viewport states, behavior, accessibility, consistency, and regressions where tools permit. **Complete when** relevant checks are marked passed, failed, or unavailable, with limits reported.
6. Separate global preferences, project decisions, and inferred patterns. Keep inferences tentative; ask before making them durable. Propose skill improvements; never self-edit. **Complete when** learning is correctly scoped—or none is recorded—and the skill remains unchanged absent approval.

## Output Contract

For substantive reviews, include an executive summary, evidence (visual when available), prioritized findings, technical references, proposals or alternatives, and validation. For implementation, state the files/surface changed and observed checks. Keep small requests concise; disclose unavailable evidence and unresolved risks.

## References

- For visual direction, project identity, or conflicting design goals, load [design principles](references/design-principles.md).
- For a broad audit or evidence-backed review report, load [inspection and reporting](references/inspection-methodology.md).
- For natural-language critique or element-anchored comments, load [feedback and visual comments](references/feedback-workflow.md).
- For layout across viewport sizes, load [responsive evaluation](references/responsive-guidelines.md).
- For keyboard, screen-reader, contrast, or form checks, load [accessibility evaluation](references/accessibility-guidelines.md).
- When creating or changing reusable UI, load [component design](references/component-guidelines.md).
- For token audits, shared-component consistency, or Figma/code/interface comparison, load [design-system guidance](references/design-system-guidelines.md).
- When classifying preferences or proposing a skill-methodology change, load [learning and controlled evolution](references/learning-methodology.md).
