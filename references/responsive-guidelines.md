# Responsive evaluation

Evaluate the interface as a continuous, content-driven layout across the environments the project supports. Do not assume that one desktop and one phone screenshot represent every user.

## Inspect

- Start with existing breakpoints, responsive tokens, and supported device/browser targets; do not introduce a new breakpoint system casually.
- Check narrow and wide layouts plus meaningful intermediate widths where content, navigation, or controls may collide or change behavior.
- Verify text wrapping, zoom/reflow, overflow, sticky/fixed elements, tables, dialogs, images, and touch target spacing where relevant.
- Test content extremes and localized/long text when available. Ensure controls remain visible, ordered, and operable without horizontal scrolling unless the content itself requires it.
- Consider orientation and input modality when they change task success.

## Recommend

Prefer fluid sizing and content-aware layout changes. Change hierarchy or navigation only when the task and evidence justify it. Preserve readable line lengths, clear focus, accessible names, and the same essential information and actions at each size.

## Validate and report

Use available rendered captures or browser checks at representative widths. Name the exact widths/devices/states actually checked. If only source inspection was possible, report that limitation rather than claiming responsive validation. Separate existing layout defects from regressions caused by the change.
