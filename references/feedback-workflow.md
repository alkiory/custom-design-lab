# Feedback and visual comments

Translate feedback into an observable target and an explicit authorization boundary before acting.

## Natural-language feedback

1. Preserve the user's intent and exact scope. Clarify only consequential ambiguity.
2. Identify the referenced surface, state, and desired outcome. If “make it cleaner” or similar is underspecified, inspect and propose a direction rather than silently redesigning.
3. Separate preferences (“I prefer denser layouts”) from project requirements (“this form must expose all fields”) and from a one-off decision.
4. Link each recommendation or change to the feedback it addresses. Do not use feedback as permission to alter unrelated content or components.

## Element-anchored comments

Use a Figma selection, screenshot annotation, DOM node, or other visual anchor only when the active environment exposes it and the identity of the element is reliable. Preserve the anchor's screen/frame, element, state, and comment text. If the tool supplies only a screenshot or plain text, describe the target by visible landmarks and state uncertainty; never claim an annotation was attached.

## Resolve conflicting feedback

Show the competing goals, evidence, and consequences (for example: compactness versus readability, or brand expression versus status clarity). Offer a recommendation and a meaningful alternative when the choice affects the outcome. User instructions override inferred preference; consequential unresolved choices need user input before implementation.

## Close the loop

For an authorized change, report the feedback addressed, target changed, any constraint retained, and checks performed. For a proposal-only request, stop at the recommendation. Treat repeated feedback as a possible preference pattern only after it is clearly recurring, and ask before saving it durably.
