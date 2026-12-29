# Stack choice

Use the user's existing stack first. Otherwise pick the smallest one that fits, check its current docs, and explain why.

| Need | Good default |
|---|---|
| Small 2D game, shared by link | HTML5 Canvas with TypeScript or plain JS |
| 2D with physics, tilemaps, many scenes | Phaser |
| 3D in the browser | Three.js |
| Store release, larger 2D or 3D | Godot |

## Structure

`config` (numbers) · `input` · `state/scenes` · `entities` · `systems` · `ui` · `audio` · `assets` · `save`

## Required behavior

- Frame-rate independent movement (delta time or fixed step, with the delta capped).
- Scales to any screen and keeps safe areas; touch targets at least 44px.
- Pause when the window loses focus; audio starts after the first user action.
- Versioned save data that survives a corrupt or missing value.
- No per-frame allocations in hot loops; pool bullets and particles.
- Text in one strings file; Arabic renders right-to-left with correct shaping.
