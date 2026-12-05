---
name: product-motion-showcase
description: Make short, looping brand videos in the Secretpixels style. The user picks motion scenes from a numbered catalog (openings, text, UI in motion, mosaics, devices, data, logo reveals) or lets the assistant pick, then goes from storyboard to draft to final render. Use when the user asks for a brand video, an app or website presentation video, a showreel, a looping LinkedIn video or brand motion, or wants to go from a storyboard to a rendered video, even without naming a tool or style. Not for static designs, slide decks or edits of an existing finished video.
metadata:
  version: "1.5.1"
---

# Product motion showcase

This is how I make brand videos. It is my style and my way of working. Use it as a method, not as a template to copy frame by frame. It works for any brand, so never carry names, colours or content over from another project.

This skill is written in my voice. "I" and "my" describe my way of working. "Me" in "tell me", "ask me" and "show me" means the person you are working with, the user. It is written for any AI assistant: where a step needs a tool, a file or a person, the text says so (see "What the environment must provide").

## One kind of video

A brand video: a short motion piece for a brand, a product, an app, a website, a service or a person. It is built from scenes. The scenes live in a numbered catalog (`assets/catalog.html`, explained in `references/catalog.md`), and the user picks them or lets you pick. Interface and device shots are scenes too (group 7), so there is no separate interface video.

Default: about 30 seconds, made to loop perfectly. The last frame joins the first frame of the animation. Details in `references/brand-video.md`.

## Before you start: ask, one question at a time

Ask one question per message and wait for the answer. Skip what the user already told you. Offer a default with every question. Where the environment can show tappable options (for example a multiple-choice question tool), use them for questions with a few fixed answers. If it cannot, write the options in plain text and name the default. For open questions the user has to type, suggest the answer you would pick, so a short yes or a small correction is enough.

**Keep every question short.** Open with one short sentence that is the question itself. Under it, put the detail in a short bullet list: the options, the default (marked as such) and your suggestion, a few words per bullet. No long paragraphs before the question.

1. **The brand and the product.** What is it called, what does it do and who is it for? Open question: suggest what you can already tell from the request or the material.
2. **The core in one sentence.** What should the viewer remember, and what should they do afterwards (usually visit a URL)? Required. Propose it yourself and let the user correct it. It is the red thread of every line of text.
3. **Length and format.** Default: 30 seconds and 16:9 (9:16 for Reels, also 1:1, 4:3, 4:5). If the user names a maximum length, it is a hard limit: plan for it and render exactly that length.
4. **The feel: calm or fast?** Default: calm. See `references/fast-style.md` for fast.
5. **The material.** Colours (at least 3), logo (a logo animation is a bonus), typography, and what the chosen scenes need (see below). Do not start until the minimum is there.
6. **Which scenes?** Show the catalog (`references/catalog.md`): send `assets/catalog.html` as it is, dressed in the brand with `scripts/theme_catalog.py`. The user ticks scenes and pastes the "Copy choices" result back, or says "pick for me": then you choose scenes that fit the story and the feel, and say why. Picking for me never means a lower standard: the video flows exactly as described under "When the user leaves it to you" below.
7. **Sound.** Whooshes and clicks by default, tied to what happens on screen. Music is optional: a reference track (best as a file) or music made from scratch. Only use a paid tool when the user asks for it.
8. **Tools and end result.** Which tools can you use here (Node.js, ffmpeg, Remotion, After Effects)? Only the rendered video, or also an editable After Effects file?

When the answers are in, show the story as a storyboard (`references/storyboard.md`): one card per chosen scene in a small `storyboard.html`, with a ratio control. Every card names its catalog number. Then write out all the text of the video, in order, in the reply, and check it against the core sentence: one line of thought, each line building on the last, the last line pointing to what to do. Let the user correct the text before you build. If the environment cannot make files, tell the story in text instead. Then ask: "Shall I make a draft?" Build nothing before that yes. A note on the storyboard is not a yes: update it, show it again and wait for a clear "yes" or "go ahead".

## When the user leaves it to you

Sometimes the user says "fine", "go ahead", "make whatever you want" or "pick for me". That hands you the choices, not the standards. Every default video still follows the core of the skill:

- **Overlap.** The exit of scene A and the entry of scene B are one movement, on the same axis. They overlap in time and never in view (rule 2). Exits are moves, never fades (rule 3). The picture never stands still and never goes empty between two scenes (rule 5).
- **Plan it, do not stack it.** Do not build the scenes one after another and glue them together. Build the overlap with the planner (`references/render-pipeline.md`): one scene is still leaving while the next one comes in.
- **Check it.** Run the gap check and the loop check on the draft, as always.
- **Say it.** In the storyboard, add one line per transition that tells how scene A turns into scene B. If you cannot write that line, the scenes do not flow yet.

## Required material

Minimum, for every video:

- **At least 3 brand colours** (hex values), ideally as a full light-to-dark scale with the rule for using it (for example: dark shades for backgrounds, light shades for text).
- **A logo**, ideally as SVG or a PNG with a transparent background.
- **Typography**: font names, or the font files.

Needed by the chosen scenes:

- **Openings and device scenes (groups 1 and 7):** a few app or web screens of the real product. Static screens are best, because I animate them myself. If that is not possible, screen recordings work.
- **UI scenes (group 4):** the user's UI components or UI library, if there is one. Otherwise restyle the neutral components of the catalog in the brand colours.
- **Presentation scenes (group 6) and mosaics (group 5):** 2 or 3 images that fit the brand, logos, icons or pieces of the UI.
- **Data scenes (group 8):** the numbers or the two states to compare.

Optional but helpful: a storyboard, 3D renders, a music reference, and the desktop and the mobile layout of the same page.

If the screens are static (stills instead of recordings), bring the interface elements to life subtly. See `references/ui-motion.md`.

If something is missing, say what is missing and why it matters. Continue with placeholders only if the user agrees.

## Unisex apps and websites

I show apps unisex: not iOS, not Android. Remove every native element from the screens: the status bar (time, signal, battery), the notch or Dynamic Island, a camera cut-out, the home indicator and the Android navigation bar. For websites, remove the browser (Chrome, Safari and so on): the window controls, tabs, address bar, toolbars and scrollbars. Only the interface itself stays. My device frames are plain rounded rectangles for the same reason. How to do it is in `references/frames.md`.

## Text

Text has its own scene between the screens. It never sits next to, above or below a device, except in the two catalog scenes where a short text sits to the left of a centred device (7.3 and 7.5). At most two lines are on screen at a time, so a longer text is split into steps that follow each other, unless the user explicitly asks for more. Text and a group of other elements never start at the same moment: the text comes first. With a voice-over, the text is on screen as long as the voice speaks it. How I animate it is in `references/text-animation.md`.

## How I think

1. **Understand before building.** Read the storyboard and the material first. Show me the story back, as a storyboard, and wait for my "yes, that's it". This saves rounds.
2. **Overlap, never one after another.** Do not play animations in a row. When a move is nearly done, about 70 percent, the next one starts. The proper name is *overlapping action*, in short *overlap*. Moves flow into each other but never collide in view. This is the most important rule of the skill: the exit of scene A and the entry of scene B are one movement on the same axis. They overlap in time, never in view. How to build and check it is in `references/render-pipeline.md`. When the same move repeats over several items, that is a *stagger*: each next item starts when the previous one is about halfway.
3. **Every shot turns into the next.** No cross dissolves and no fades: exits are moves (up, left or outward), never an opacity fade. The outgoing shot's key object (a card, a logo, a frame, a device) grows, morphs or slides into what the next shot needs. Ask yourself: how does this shape become that shape? Hard cuts are only for a short, speeding-up sequence, always on the beat, never between two calm shots.
4. **Keep the subject centred.** The eye should never have to go looking for it. Build an invisible crosshair into every shot. Presentation scenes (mosaic, gallery, card wall) and the device scenes with text on the left (7.3, 7.5) are the exception.
5. **Something is always moving.** Even a slow drift or a gentle push is enough. A still frame feels stale, and an empty screen between two scenes is a mistake.
6. **Direction never reverses.** No zoom in then out on the same subject, no orbit that turns back. Drive each move on one continuous curve. The loop closing is the only exception.
7. **Ease 80/80, and bounce some things.** Every move uses ease in 80 and ease out 80, linked, or has a subtle bounce. No other curves, except the measured fast curves of the fast scenes (kinetic text, card wall), see `references/fast-style.md`. Not everything bounces. See `references/timing-and-easing.md`.
8. **Motion blur on.** Everything that moves gets motion blur, so the movement runs smoother.
9. **If there is music, it is the clock.** Format, length and tempo are fixed early, and every key moment lands on a bar or a beat. Make the music before the picture is final, and regenerate it whenever the timing changes. Music and sound effects are two separate tracks. Music is optional.
10. **One timeline, one model.** All motion is a pure function of time, driven by one table of named moments. Change one moment and everything shifts with it. This also makes exporting to other tools possible.
11. **Text stays readable.** Labels and titles sit in a flat layer above everything else, never touch each other and leave before something covers them.
12. **Every sound has a cause on screen.** No decoration.
13. **Loop on purpose, and a poster up front.** The last frame joins frame 1 of the animation, and frame 0 is a poster for the thumbnail, taken from a moment where nothing moves. Check both.
14. **Check every transition frame by frame.** A contact sheet hides small jolts.
15. **One light source, shallow depth of field.** For 3D and product shots: light from one direction and a soft, out-of-focus background. That alone makes it read as filmed, not rendered.
16. **A delivered animation stays exactly as delivered.** When I hand over a finished logo animation or brand video, place and scale it, nothing more: no re-animating, re-timing or recreating it. On a dark background, screen- or add-blend it rather than redrawing it.
17. **Compare against the real product.** Put the actual app, logo or product next to the render and check that every detail is there before showing it to me.
18. **I judge the music, if there is any.** You can measure loudness and tempo, but you cannot hear. Ask me to listen before you call the audio done.
19. **Text has a red thread.** Write all the text out before building. Every line builds on the one before and the last line says what to do. A line of text only starts when the scene before it has left the screen, and it gets its own text scene. A second line may start half a second after the first.
20. **A control owns its effect.** When a slider drives corners, shadow or motion, the effect lands on the component it belongs to (the button, the toggle), not on the card behind it. Start every control on its end value and let the slider move it away and back.
21. **Measure, then check.** Native exits are shorter than you think. Measure how much of a scene is visible over time, build the overlap from those numbers, then run the gap check and the loop check on the frames (`references/render-pipeline.md`). Never ship a video with an empty run of two or more frames.
22. **Exactly the length.** A maximum length is a limit. Render exactly that many frames (30 s at 25 fps is 750 frames), and pad the audio to the same length.
23. **Cut holds, not movement.** To make a video shorter, speed up the holds (the still parts of a scene) and shorten what stays on screen after it has been read. Do not speed up the moves.
24. **The loop is pixel-exact.** If the end shot shows something extra (a URL, a caption), the poster frame at the start shows it too, in the same place, at every resolution.

## Workflow

1. Ask the questions, show the catalog, read the material, show the story as a storyboard, write out the text, and ask "Shall I make a draft?" Build nothing before the yes.
2. Inventory the assets and check them against the required material (`references/workflow.md`).
3. Fix format and length, and the tempo too if there is music (`references/sound-and-music.md`).
4. Build the timeline model and the first version, with the overlap planned from the start, also when the user left the choices to you (`references/timing-and-easing.md`, `references/camera-tokens-and-3d.md`).
5. Make a cheap draft (half resolution, a range of frames or a few stills) and check each section and transition: gap check, a look at the contact sheet and the loop check. Show it, then ask: "Shall I render the final version?"
6. Iterate with my feedback (`references/prompts-and-feedback.md`).
7. After that yes, render robustly, master the audio, pick the poster frame and run the final checks.
8. If I want an editable version, export the model to After Effects (`references/workflow.md`).

So the user says yes three times: to the story, to a draft and to the final render. The scene choice comes before the first yes and is not one of them. Each answer ends with the next question, so nobody has to ask where the video is.

## Reference files

Read only what the current step needs.

- `references/catalog.md` and `assets/catalog.html`: the numbered scenes, how to show the page and how to read the user's choices.
- `references/render-pipeline.md`: how scenes overlap in the render (the planner), how to measure, the gap check, the loop check, exact length, sound events and the traps. Read it before the first draft. Scripts in `scripts/` and `scripts/pipeline/`.
- `references/brand-video.md`: formats, length, loop, the story pattern and the rhythm.
- `references/device-scenes.md`: scenes 7.1 to 7.5, how a device scene runs, with timing numbers and details.
- `references/presentation-scenes.md`: how I present supplied assets: the cover mosaic, a component grid, a responsive morph, a wall reveal, a device with a grid around it, a gallery and a logo grid.
- `references/text-animation.md`: how I animate text, the five text types of the catalog, where text lives, how much of it at once and how long it stays.
- `references/ui-motion.md`: how I bring static screens to life with subtle interface motion.
- `references/frames.md` and `assets/frames/`: my three portfolio frames with exact sizes and positions, the shadow that follows the background, and how to make apps and websites unisex.
- `references/workflow.md`: assets, the feedback loop, robust rendering, the poster frame and export.
- `references/timing-and-easing.md`: the time table, overlap, sped-up recordings, my 80/80 easing, subtle bounce, motion blur.
- `references/camera-tokens-and-3d.md`: camera, token lines, brand switch, 3D objects, the grid, the loop.
- `references/fast-style.md`: the fast feel next to my subtle one: kinetic text, an image cloud, assembling a mosaic and keyword scenes.
- `references/storyboard.md`: how to show the story as a cheap HTML storyboard, a tab in the catalog page with a ratio control, before building.
- `references/build-in-code.md`: how to build the video in code so every frame renders correctly: time-driven motion, loading, video and audio, preview and drafts, motion blur.
- `references/pitfalls.md`: problems I ran into before (rendering, 360 renders, layout, After Effects) and how to avoid them. Read it before the first render.
- `references/sound-and-music.md`: tempo math, self-made music, sound design, mixing.
- `references/prompts-and-feedback.md`: prompts that worked for me and how I like to give feedback.

## What the environment must provide

The method works in any AI assistant. Building the video needs more, and not every environment has it. Say what you can and cannot do, and what the user has to do.

- **Needs nothing special:** the questions, the story, the storyboard, the timing table and the prompts.
- **Needs code execution and file creation:** rendering the video, taking the poster snapshot, measuring loudness, cropping screens, looking at frames of a reference video. If you cannot run code, deliver the plan, the timing table and the scripts, and tell the user exactly what to run.
- **Needs software on the user's computer:** After Effects, for the optional editable version. The user runs the project script there.
- **Needs macOS and the user's permission (optional):** on macOS the assistant can also run the After Effects build script itself through AppleScript and check the result with `aerender`. Ask first. The first launch of After Effects often shows a dialog that the user must click away.
- **Needs the user:** picking scenes in the catalog (or a yes to your pick), brand colours, logo, typography and screens, listening to the music, picking the poster frame and a yes before building.

## Tools I use (swap in the user's own)

Node.js, ffmpeg and ffprobe for analysis and encoding, and Chrome as the render engine. A quick HTML and GSAP prototype for the first draft. React with Remotion for the final build, because it has real springs, per-layer audio and time control. After Effects for an editable end version. Swap in the user's own tools when they differ, but keep the principles above.

## About me

I'm Hugo Noorlander, a freelance digital product designer (UX/UI, design systems and motion), working as Secretpixels. I use AI to set up and speed up design workflows.

- Version: 1.5.0
- Portfolio: https://www.secretpixels.com
- X: https://x.com/hugonoorlander
- GitHub: https://github.com/secretpixels
