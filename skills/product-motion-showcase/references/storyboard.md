# Storyboard

After the questions, I show the story as a storyboard before I build anything. It is cheap: one small HTML file and no rendering.

## Contents
- How to make it
- Card
- Scene snippets
- Music strip
- Rules

## How to make it

The storyboard lives inside `assets/catalog.html`. That page has two tabs, Catalog and Storyboard, and one shared ratio control. The storyboard tab is filled from a small template that sits inside the file. The scenes are my catalog scenes, dressed in the user's brand, so the storyboard shows what the video will really move like.

1. **Dress the catalog in the brand.** Write a small `brand.json` from the material (name, font, colours, the text for the kinetic, soft blur and scale in scenes, the text for the masked rise, the two device texts). `assets/example-brand.json` is a filled-in example and run `python3 scripts/theme_catalog.py assets/catalog.html brand.json themed.html`. The script only changes colours, font and words, so it costs no tokens to read the page. Keys are listed at the top of the script.
2. **Fill the storyboard.** Copy `themed.html` to `storyboard.html` and make small text replacements, never a rewrite:
   - Replace `{{TITLE}}` (twice) and `{{META}}` (length, tempo, frame rate).
   - Replace `<!-- SCENES -->` with one card per scene (see Card below).
   - Replace `data-start="catalog"` with `data-start="sb"`, so the page opens on the storyboard.
   Until the placeholders and `<!-- SCENES -->` are replaced, the Storyboard tab shows an empty state ("No storyboard yet", dashed ghost cards and a "Browse the catalog" button). It switches itself off when the cards are in. Do not remove it from the template.
   - On every card after the first, add one line that says how the scene before it turns into this one, for example "the grid exits up while the title comes in from below". If you cannot write that line, the scenes do not flow yet (rule 2 and 3).
3. **Play it.** Two buttons sit in the storyboard tab. *Play with real scenes* plays the catalog scenes after each other on the card times, in the user's brand, with pause and a scrubber. *Play as wireframe* is the cheap grey version of the same rhythm. Scenes that need the user's own material (a delivered logo animation, a screenshot) stay placeholders until the draft.
4. Send `storyboard.html`. Tell the user to open it, press play, and try the ratio buttons. After feedback, edit the cards and send the file again.

If the environment cannot make files, tell the story in text instead.

## Pictures on the cards

Each card with a catalog number shows a still of the real scene in the user's brand, not a sketch. It picks a moment on its own. When that moment is poor, add `data-still="4.5"` (seconds into the scene) to the card. Cards without a number keep a plain placeholder.

Device scenes (7.3, 7.5) put text beside the device, so keep that text short: two lines of about ten characters.

## Cards that can play

- Write the time as `5.4 to 8.0 s` in the line under the title. Play reads it.
- Put the catalog number in brackets in the title, for example `Masked rise (2.4)`. A card with two numbers, such as `(4.1, 4.2)`, splits its time between them. A card without a number plays as a placeholder.
- When the same scene is used twice with different words, add `data-off="3.3"` to the card: it starts that far into the scene, so it shows the next text line.

## Card

```
<section class="card"><h2>1 Hook</h2><p class="when">0 to 4 s | bars 1-2</p><div class="frame">CONTENT</div><p class="cap">One sentence.</p></section>
```

Add the class `two` to the section when the frame holds two devices. In a tall ratio the template then shows a note that there is no two-device frame.

## Scene snippets

Paste one of these as CONTENT. Add the extra class to `frame` where it says so.

- **One device:** `<div class="device"><div class="hd"></div><div class="cards"><i></i><i></i><i></i></div></div>`
- **Two devices** (card class `two`): `<div class="device d1"><div class="hd"></div></div><div class="device d2"><div class="hd"></div></div>`
- **Web:** `<div class="web"><div class="bar"></div><div class="body"><div class="img"></div><div class="t"><i></i><i></i><i></i></div></div></div>`
- **Text** (frame class `frame txt`): `<p class="big">Line one<br>line two</p><p class="sub">Second text</p>`
- **Grid of cards or logos** (frame class `frame cf`): `<div class="cells"><i>1</i><i>2</i><i>3</i> ...</div>`. The numbers show the order they pop in.
- **Gallery panels** (frame class `frame pn`): `<div class="pan" style="left:3.7cqh;width:66cqw"><i class="d"></i><i class="d w"></i></div><div class="pan" style="left:calc(7.4cqh + 66cqw);width:66cqw"><i class="d"></i><i class="d p"></i></div>`
- **Cover mosaic** (frame class `frame mo`): `<div class="p t"><b>Title</b></div><div class="p"><i class="d"></i><i class="d w"></i></div>` and three more panels like the second one.
- **End** (frame class `frame end`): `<div class="mark">logo</div><div class="name">Name</div>`

## Music strip

Only when the video has music. One more section after the cards, with the bars as columns:

```
<section class="music" style="--bars:15"><h2>Music and timing</h2><p class="when">120 BPM | 1 bar = 2 s</p><div class="track"><div style="grid-column:1/3">Hook</div><div style="grid-column:3/5;--c:var(--purple)">Statement</div></div><p class="note">Hook beat, no fade-in. Stinger at the end.</p></section>
```

## Rules

- Five to nine cards, one per scene. Each card names its catalog number (`catalog.md`), for example `2.4 Masked rise`. Never more than nine.
- Wireframes only. Do not embed assets. Name the assets in the caption.
- One sentence per caption, and only the words that matter inside a frame.
- It is a sketch, not the design. The header says so.
- Follow the rest of the skill in the sketch: a mosaic as the cover for a promo or a brand video, and text in its own scene, never next to a device (except 7.3 and 7.5).

## Pace and length

Give each scene on the page about 2.5 seconds and let the next one start before the last has ended. When the user says it feels too thin or too slow, add scenes before you speed anything up: the component groups 4.1 to 4.7 are an easy way to show everything a product offers, one group per scene. Put claims such as "works with every AI agent" or "plugin available" in a text scene of their own (2.2) between the visuals.
