---
name: ducs-game-studio
description: Build a complete, polished, publishable game, not a throwaway demo. Use when the user asks to make, finish, improve or publish a game, including Arabic requests such as "اعمل لي لعبة" or "حسّن اللعبة".
---

# DUCS Game Studio

Goal: a game a stranger can open, understand, enjoy and replay. A moving square with a score is not done.

## Read only what the stage needs

| Stage | Read |
|---|---|
| Brief | `references/brief.md` |
| Choosing the stack and building | `references/tech.md` |
| Look, sound and feel | `references/art-and-feel.md` |
| Before saying "done" | `references/quality-gate.md` |

## Stages (in order)

1. **Brief.** Fill the one-page brief. Ask at most 3 questions, only about things that change the game. Fill the rest yourself and list your assumptions. Show it and wait for approval, unless the user said to decide yourself.
2. **Core loop.** Build only the main action with placeholder shapes. It must already be fun for 30 seconds. If it is not, change the mechanic before adding anything.
3. **Vertical slice.** One level at final quality: art, sound, effects, menus, win, lose, restart. Show it to the user.
4. **Content.** Add levels, enemies and progression as data, not copied code. Introduce one new idea at a time.
5. **Polish.** Apply the feel checklist, then tune numbers by playing.
6. **Gate.** Run the quality gate and fix what fails.
7. **Ship.** Produce the build, run instructions, store text and asset credits. Publishing needs the user's approval.

## Rules

- Original name, characters, art and music. A genre or mechanic may inspire; never copy another game's assets or identity.
- Keep tunable numbers in one config file so feel changes are cheap.
- Keep `PROJECT_STATE.md` current: stage, what works, what is untested, next step.
- State scope honestly. A small 2D game can be finished in this workflow; large 3D or online games need more work, assets and testing. Say so before starting and propose a first version.
- Never claim it was played or tested on a device when it was not.
