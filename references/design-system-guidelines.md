# Design-system guidelines

Audit the system as relationships between tokens, components, patterns, and rendered surfaces. A list of token values alone does not establish how the system behaves.

## Audit sequence

1. Locate canonical token, component, and usage sources. Identify aliases, themes, platform variants, and documented exceptions.
2. Trace representative tokens into components and rendered UI. Look for duplicated values, near-duplicates, naming drift, unused definitions, hard-coded overrides, and inconsistent semantic roles.
3. Compare Figma, source code, and live interface only when each source is accessible. Record the version/state and evidence for each mismatch; do not assume one source is current without confirmation.
4. Group findings by impact: accessibility or semantic errors, cross-surface inconsistency, maintainability, and isolated cosmetic drift.
5. Recommend the smallest coherent correction and identify affected consumers, migration needs, and validation evidence.

## Change boundaries

Treat global tokens, shared components, and global rules as broad-impact changes. They require explicit approval even when discovered during a local request. Preserve semantic token intent; do not rename, delete, or globally remap tokens as incidental cleanup.

## Validate

Check representative components, states, themes, and surfaces that consume changed values. Verify contrast and responsive behavior when those are affected. Compare design files and code only with actual access. Report checked consumers and any unverified blast radius; never claim synchronization across Figma, repositories, or agents without a real mechanism and observed result.
