# Component design

Treat components as reusable interaction and visual contracts. Reuse an existing component when it satisfies the need; do not create a new abstraction solely to make one screen look consistent.

## Inspect before changing

Trace the component's consumers, tokens, variants, states, responsive behavior, and accessibility semantics. Check whether a local variant can solve the problem without changing shared behavior. A shared component change can affect surfaces beyond the current request and may need explicit approval.

## Define a useful contract

For a new or revised component, describe:

- Purpose, content hierarchy, and appropriate use.
- Required and optional inputs, defaults, and content limits.
- Supported sizes/variants and the conditions for each.
- Interaction states: default, hover, focus, active, disabled, loading, empty, success, and error as relevant.
- Keyboard and assistive-technology behavior.
- Responsive and localization expectations.
- Token relationships and examples of correct/incorrect use.

Avoid exposing styling knobs that undermine the design system. Prefer meaningful variants over arbitrary combinations, and keep state ownership clear. Do not copy component markup or tokens into a new one when an existing primitive can be composed safely.

## Validate

Check all changed states, consumers, and relevant viewports. Look for regressions in shared usages, not only the target screenshot. If exhaustive consumer validation is unavailable, state which consumers were checked and the residual risk.
