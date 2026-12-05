# Product motion showcase

My way of making motion videos for apps, websites and brands: real screen recordings, camera moves, overlapping animation, a music-driven edit and a perfect loop.

Built from my own work as a freelance UI/UX and product motion designer. I use it to speed up my workflow, and now you can too.

By [Secretpixels](https://github.com/secretpixels).

## One kind of video: a brand video

A short motion piece for a brand, a product, an app, a website, a service or a person. It is built from scenes, and it is made to loop perfectly.

- **A catalog of scenes.** One page, `assets/catalog.html`, shows 53 numbered scenes in 11 groups as looping wireframes: openings, text types, a card ring, UI in motion, mosaics, presentation scenes (including a motion wall of live examples), devices, data, brand scenes, zoom-outs and full scenes. You tick the ones you like and copy your choices. Or let the assistant pick for you.
- **Formats:** 16:9, 9:16, 1:1, 4:3 and 4:5.
- **A red thread in the text:** the core sentence first, then all the text written out and checked before anything is built.
- **Three yes-moments:** the story as a storyboard, a draft, and the final render.

## What it gives your AI assistant

- Questions, asked one at a time, each with a short opening line and a few bullets, so it starts with the right brief. The first ones are the brand and product, and the one sentence the viewer should remember.
- The catalog of numbered scenes, with a ratio control, a Solo / In context switch, speed and pause.
- A render pipeline in which every scene flows into the next, with a planner, a measurement step, a gap check, a loop check and exact length (`references/render-pipeline.md`).
- Two feels: my subtle one and a fast, kinetic one (kinetic text, quick cuts, assembling a mosaic).
- A cheap storyboard in HTML, a tab next to the catalog with the same ratio control, shown before anything is built.
- How I bring static screens to life with subtle interface motion, and how UI components are driven from a timeline.
- A shadow that follows the background, with ready-made layers for the frames.
- Presentation scenes for supplied assets: a component grid, a responsive morph, a wall reveal, a device with a grid around it and a gallery.
- A list of required material: at least 3 brand colours, a logo and typography, plus what the chosen scenes need.
- A poster frame for the thumbnail, taken from a moment where nothing moves.
- Motion blur on everything that moves, for smoother motion.
- My timing rules: overlapping action, stagger, my 80/80 ease and a subtle bounce on some elements.
- How I handle the camera, token lines, labels, a brand switch and 3D objects.
- How I tie everything to the music, with the tempo math.
- A robust render and check routine.
- Music that starts with a hook and ends for real, not with a fade-out.
- The prompts and feedback style that work for me.

## Install

It is one skill folder in the open Agent Skills format. Install it as a folder in Claude Code or Codex, and upload it in the Claude app and in ChatGPT where Skills are available. Availability and exact steps vary by product and workspace. Step by step: see [INSTALL.md](INSTALL.md). The ready-made ZIP is on the Releases page, under Assets. For the Claude app, use that ZIP and not Code > Download ZIP.

## Requirements

- An AI assistant that supports Agent Skills.
- The method (questions, story, timing, prompts) needs nothing else. Rendering a video needs an environment that can run code and create files. After Effects is optional, for an editable version.

## Use it

Ask your AI assistant for a brand video, or share a storyboard and say "make this into a motion video". The skill asks its questions one by one, tells your story back and only builds after you say yes.

## What is inside

```
INSTALL.md
CHANGELOG.md
skills/product-motion-showcase/
  SKILL.md
  agents/openai.yaml
  assets/catalog.html
  assets/frames/
  scripts/
    theme_catalog.py
    check_gaps.py
    check_loop.py
    pipeline/   (render_frames.py, measure.py, sfx.py: reference scripts)
  references/
    catalog.md
    brand-video.md
    device-scenes.md
    frames.md
    ui-motion.md
    text-animation.md
    presentation-scenes.md
    fast-style.md
    storyboard.md
    workflow.md
    timing-and-easing.md
    camera-tokens-and-3d.md
    sound-and-music.md
    build-in-code.md
    pitfalls.md
    render-pipeline.md
    prompts-and-feedback.md
```

Version 1.5.1. Plain text, images and one self-contained HTML page. `agents/openai.yaml` is optional metadata for ChatGPT and Codex.

## About me

I'm a freelance digital product designer (UX/UI, design systems and motion), working as Secretpixels. I use AI to set up and speed up design workflows.

- Portfolio: https://www.secretpixels.com
- X: https://x.com/hugonoorlander
- GitHub: https://github.com/secretpixels

## License

MIT
