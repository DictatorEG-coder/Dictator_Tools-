# Game Production Commands

End-to-end prompts for a publishable game. Start with `/make-game`; use the others to redo one stage. Full checklists: `.agents/skills/ducs-game-studio/`.

## /make-game
**Use when:** you have a game idea and want a finished game.

```text
Make a complete game from this idea: [IDEA].
Platform: [PHONE/DESKTOP/BOTH]. Language: [AR/EN].
Follow the ducs-game-studio skill: brief, core loop, vertical slice,
content, polish, quality gate, ship. Ask me at most 3 questions, then show
the brief. After I approve it, work stage by stage and show me something
playable at the core loop and vertical slice. Use original names and art.
Tell me plainly what is too big for version 1 and what you did not test.
```

## /game-brief
**Use when:** the idea is still vague.

```text
Turn this idea into a one-page game brief: [IDEA].
Cover one-sentence pitch, player, core loop, controls, challenge, reason to
return, visual style, sound, screens, version-1 scope, exclusions and five
checks that mean done. Offer two alternative twists. Do not write code.
```

## /art-direction
**Use when:** the game looks plain or inconsistent.

```text
Define and apply one art direction for [GAME]: palette, shapes, line weight,
lighting, fonts, UI components, particles and animation timing. Show a sample
screen first. Replace placeholders consistently. Record asset licenses.
```

## /vertical-slice
**Use when:** the core loop works and needs to prove final quality.

```text
Take one level of [GAME] to release quality: final art, sound, effects, title,
pause, win, lose, restart and first-time teaching. No new content elsewhere.
```

## /game-feel
**Use when:** the game works but feels stiff or boring.

```text
Improve the feel of [GAME]: input response, acceleration, jump forgiveness,
hit feedback, camera, particles, sound, UI motion and restart speed. Put the
numbers in one config file and list each change so I can compare.
```

## /game-ui
**Use when:** menus and HUD need work.

```text
Design title, HUD, pause, result and settings for [GAME] in its art style,
with touch and keyboard support, safe areas and correct Arabic RTL if used.
```

## /content-pass
**Use when:** the game is too short or repetitive.

```text
Plan and add content for [GAME] as data: levels, enemies, rewards and a
difficulty curve. Each step introduces at most one new idea, then combines it.
```

## /playtest
**Use when:** before release or when players get stuck.

```text
Playtest [GAME] against its brief and the quality gate. Report bugs,
confusion, unfair moments and dull stretches, ordered by impact, with how to
reproduce. Separate what you observed from what you guess.
```

## /publish-game
**Use when:** the gate passes and you want to share it.

```text
Prepare [GAME] for [ITCH/WEB/PLAY STORE]: production build, icon, screenshots
list, store text in Arabic and English, controls, credits, privacy note if
data is collected, and the platform's current requirements checked at source.
Do not upload or publish without my approval.
```
