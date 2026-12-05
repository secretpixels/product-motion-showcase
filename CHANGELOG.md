# Changelog

## 1.5.1

- **Shorter questions.** Every question opens with one short sentence and puts the detail in a short bullet list, with the default marked.
- **Overlap is a default.** New section "When the user leaves it to you": when the user says "fine, go ahead" or "pick for me", the video still flows scene into scene (overlap, exits are moves, nothing empty), is built with the planner, passes the gap and loop checks, and the storyboard names how every scene turns into the next.
- **Empty state.** The Storyboard tab of the catalog shows "No storyboard yet" with dashed ghost cards and a "Browse the catalog" button until the skill fills the storyboard in.

## 1.5.0

- **New questions.** The skill asks about the brand and product, the core sentence (what to remember and what to do), length and format, the feel, the material, the scenes, sound and tools. The "app, website or brand" and frame questions are gone: there is one kind of video.
- **Text first.** After the storyboard the assistant writes out all the text and checks it against the core sentence before building.
- **New rules (19 to 24).** A red thread in the text, a control owns its effect, measure then check, exactly the length, cut holds not movement, a pixel-exact loop. Rule 2 and 3 are stronger: scenes flow into each other, exits are moves, there are no fades.
- **New reference `render-pipeline.md`.** The planner (`__rpplan`, `__rpdet`, `__rpscene`), windows (`e`, `x`, `W`, `dl`, `push`, `only`, `rate`), measuring, draft and final, gap check, loop check, exact length, sound events and traps.
- **New scripts.** `check_gaps.py`, `check_loop.py`, and reference scripts in `scripts/pipeline/` (`render_frames.py`, `measure.py`, `sfx.py`).
- **Catalog: 53 scenes in 11 groups.** New 1.7 Logo out, text in; 3.4 and 3.5 Grid to ring; 4.8 Cursor choreography; 4.9 Cursor and sliders; 5.5 Components first; 6.4 Logo wall; 6.5 Motion wall; group 10 Zoom-out; group 11 Full scenes.
- **Catalog page.** Solo / In context per card and for all, a restart button per card, speed 0.5x / 1x / 2x, a clearer pause, a side navigation. The presets Calm, Fast and Story are gone.
- **Kinetic titles** (2.1) for every title, without a fade on the way out. Text can have a delayed second line.
- **Themer.** New `x_texts` (logo, ring, name, url) in the brand file.

## 1.4.0

- The skill now makes one kind of video: a brand video. The interface video is gone as a separate type. Frames and UI motion are scenes (group 7 Device and group 4 UI).
- New first question: "What kind of video do you want to make?"
- New `assets/catalog.html`: 38 numbered scenes in 9 groups, with a ratio control (16:9, 9:16, 1:1, 4:3, 4:5), presets (Calm, Fast, Story) and "Copy choices". The user picks scenes or lets the assistant pick.
- New references: `catalog.md`, `brand-video.md` (replaces `video-types.md`), `device-scenes.md` (replaces `interface-flow-video.md`). Removed `example-white-label-piece.md`.
- New text types 2.4 Masked rise and 2.5 Beat phrase, described in `text-animation.md`.
- Rule 4 and the text rule have an exception for the device scenes with text on the left (7.3 and 7.5). Rule 7 allows the measured fast curves of the fast scenes.
- Storyboard cards name their catalog number.
- Version number added to the skill.
- The storyboard plays: *Play with real scenes* runs the catalog scenes after each other on the card times, dressed in the user's brand. *Play as wireframe* is the cheap grey version.
- The UI scenes (4.1 to 4.7) show each component in its own card, in a bento layout, instead of one big board.
- Storyboard cards show a still of the real catalog scene in the user's brand instead of a sketch.
- New `scripts/theme_catalog.py` dresses the catalog in a brand (colours, font, texts) from a small JSON file.
- The catalog and the storyboard are one page with two tabs and a shared ratio control. `storyboard-template.html` is gone: the template sits inside `catalog.html`.

## 1.3.0

- Rules: every shot turns into the next, keep the subject centred, something is always moving, direction never reverses, one light source, a delivered animation stays as delivered, compare against the real product.
- Colour scale in the required material, and a storyboard note is not a yes.

## 1.2.0 and earlier

- First public versions: two video types, frames, presentation scenes, storyboard template, timing and sound references.
