# Accessibility evaluation

Treat accessibility as part of task completion, not a final visual polish. Match the evaluation depth to the changed surface and risk; do not claim formal conformance from a partial check.

## Practical review

- **Structure and names:** use meaningful headings, landmarks, labels, button/link semantics, and accessible names. Keep reading and focus order aligned with the visual task flow.
- **Keyboard:** reach and operate every interactive control without a pointer. Check visible focus, logical order, escape/return behavior for overlays, and absence of keyboard traps.
- **Perception:** check text and control contrast, non-color status cues, text resizing/reflow, image alternatives, captions or transcripts where applicable, and reduced-motion behavior.
- **Forms and feedback:** associate labels and errors with fields; identify errors in text; preserve entered data; announce important asynchronous status when the platform supports it.
- **Interaction:** use sufficiently targetable controls and avoid timing, motion, or gesture-only requirements without an accessible alternative.

## Evidence and tools

Combine code inspection with keyboard, zoom, and assistive-technology checks when available. Automated scanners find only a subset of issues. Name the tool and surfaces actually checked; state untested paths and limitations. Do not claim a WCAG level unless the evaluation scope and evidence support that specific claim.

## Scope control

Fix accessibility defects inside an explicitly authorized change. If a review discovers a major issue outside a localized request, report it and propose a separate change rather than silently expanding the implementation.
