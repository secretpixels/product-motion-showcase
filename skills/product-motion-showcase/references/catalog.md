# The catalog

`assets/catalog.html` is one self-contained page that shows every scene as a small looping wireframe. The user picks scenes from it. Ship it as it is and do not read it into your context: it is large, and everything you need is below.

## How to use it

1. Show the file to the user (send it, or open it, whatever the environment allows). If the environment cannot show files, list the groups below in text, with their numbers.
2. The user ticks scenes, picks a ratio and presses **Copy choices**. Each card has a Solo / In context switch, a restart button, and the page has a speed control (0.5x, 1x, 2x) and a pause button. They paste the result here. It looks like this:

```
Ratio: 9:16
Scenes: 1.1 Strip, 2.4 Masked rise, 7.2 Phone centred
```

3. If the user says "pick for me", choose scenes that fit the feel and the story, say which and why, and let them correct it. If they paste "pick for me" as the scene list, do the same.
4. The storyboard is a tab in the same page (`storyboard.md`), so the user stays in one file.
5. Put the chosen scenes in a story order (`brand-video.md`) and draw the storyboard from them (`storyboard.md`). Every card names its catalog number.

## What the catalog is

- Wireframes in a neutral palette. They show movement and timing, not design. Rebuild every scene in the user's own colours, type and screens.
- Every scene loops in 6 seconds. In the video a scene runs as long as the story needs. Scenes are joined by the rule that every shot turns into the next.
- The ratio control changes the frame only. The scenes keep their 16:9 composition inside it. Adapt each layout to the chosen ratio when you build, and say so.
- The catalog is a menu, not a template for the whole video. Six to eight scenes fit about 30 seconds.

## Scenes

53 scenes in 11 groups.

| Group | Scenes | What it needs |
| --- | --- | --- |
| 1 Openings | 1.1 Strip, 1.2 Bento, 1.3 Bento 3, 1.4 Bento 4, 1.5 Bento portrait, 1.6 Row, 1.7 Logo out, text in | 6 to 8 splash or key screens. 1.7: a logo (or its animation) and a title |
| 2 Text | 2.1 Kinetic, 2.2 Soft blur, 2.3 Scale in, 2.4 Masked rise, 2.5 Beat phrase | The lines of text, see `text-animation.md` |
| 3 Card ring | 3.1 UI, 3.2 Brand, 3.3 Film, 3.4 Grid to ring, 3.5 Grid to ring, two words | A title line and the content of the cards |
| 4 UI | 4.1 Controls, 4.2 Buttons, 4.3 Feedback, 4.4 Inputs, 4.5 Surfaces, 4.6 Navigation, 4.7 Overlays, 4.8 Cursor choreography, 4.9 Cursor and sliders | The user's UI components, or the neutral ones restyled in the brand colours |
| 5 Mosaic | 5.1 Type first, 5.2 Type + curve, 5.3 Globe, 5.4 Colour first, 5.5 Components first | Typeface, colours, icons, UI pieces, the brand icon |
| 6 Presentation | 6.1 Logo grid, 6.2 Gallery, 6.3 Card wall, 6.4 Logo wall, 6.5 Motion wall | Logos or images, see `presentation-scenes.md`. 6.5 fills 36 cards with live motion examples (text, grids, emotion, UI) |
| 7 Device | 7.1 Phone slide, 7.2 Phone centred, 7.3 Phone + text, 7.4 Desktop centred, 7.5 Desktop + text | Real screens, see `device-scenes.md` |
| 8 Data | 8.1 Counters, 8.2 Bars, 8.3 Before and after | The numbers or the two states |
| 9 Brand | 9.1 Logo reveal, 9.2 Process | The logo, the steps |
| 10 Zoom-out | 10.1 Columns from the right, 10.2 Three rows at once, 10.3 From all four sides | Cards of the product, one per column or row |
| 11 Full scenes | 11.1 Shape shift, 11.2 Code typing, 11.3 Light and dark wipe, 11.4 Code, grid, dark, ring | Code, UI pieces, a light and a dark version. 11.4 runs a whole story in one scene |

Fast scenes (kinetic, cuts on the beat): 1.2, 1.6, 2.1, 2.5, 5.3, 6.3. See `fast-style.md`. The others are calm.

Notes on the newer scenes:

- **4.9 Cursor and sliders.** A cursor clicks Save, a toggle, a checkbox and a slider. The four cards move to the top, three slider cards (Corners, Shadow, Motion) rise from below and the active card switches. The sliders drive the components: Corners rounds the button, toggle and checkbox, Shadow gives the components a shadow, Motion makes them bounce. The cards behind do not change.
- **5.1 Type first** shows the easing curve as one of its tiles. The first tile shows the brand icon, moving a little.
- **6.5 Motion wall.** The logo wall zooms out and a ring of extra cards fills in, every card with a small live example. Replace or extend the examples with the user's own.
- **1.7 Logo out, text in.** The poster logo holds for a beat, the squares dance and shoot off, the dark panel leaves upward and the title rises. If the end shot adds a URL under the logo, the poster shows it too, so the loop stays identical.

## UI scenes (group 4)

Ask whether the user has a UI library (HTML and CSS, ideally with CSS variables for colour, radius and duration). If so, build the UI scenes from it. If not, restyle the neutral components of the catalog in the brand colours. Never show a component the brand does not have.

Drive the component states from the timeline, not from the pointer. Translate the pseudo-classes into classes (`:hover` to `.is-hover`, `:active` to `.is-active`, `:focus` to `.is-focus`) and switch them at named moments. Set checked, open and value programmatically. Keep one control active at a time and dim the rest. Show a tap on a button by pressing it and then switching it, for example from filled to outline and back.

## Adding a scene

When the user asks for something that is not in the catalog, build it in the same style: a pure function of time, a 6 second loop, neutral colours, no text it does not need. Give it the next free number in its group.

## Dress it in the brand

The catalog is neutral. To show the user's scenes in their own colours, font and words, run `scripts/theme_catalog.py` (see `storyboard.md`). The motion stays as it is.

## The UI group (4.1 to 4.7)

Every component in group 4 sits in its own card, laid out like a bento (for 4.1 that is the Bento 4 grid: four cards in two rows). The cards themselves do not animate in yet. Only the controls inside them move.
