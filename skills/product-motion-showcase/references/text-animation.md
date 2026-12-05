# Text animation

How I animate text. Treat it as a method, not as exact numbers. The timing follows the text, and the voice-over if there is one.

## Contents
- Where text lives
- How much text at once
- How a line comes in
- How a line goes out
- How long text stays
- Two sentences in a row
- Text and other elements
- Playful text
- Text types in the catalog

## Where text lives

Text never sits next to, above or below a device. If text is needed, it gets its own scene between the screens, and nothing else is in that frame. The one exception is the catalog scenes 7.3 and 7.5, where a short text sits to the left of a centred device.

## How much text at once

- Two lines at most on screen at the same time. Never ten text fields stacked.
- A longer text is split into steps that follow each other. Split where the sentence naturally pauses.
- Only show more than two lines when the user explicitly asks for it.

## How a line comes in

- Every line has its own mask: a box with the height of the line. The words rise from below the bottom edge of that box into place. No fade and no scale.
- The words follow each other with a very small stagger. In my example it is about 1 frame per word, and it continues from the first line into the second.
- No typewriter effect for sentences: no letter by letter typing with a cursor. The line reveal is my standard.
- Every word moves about one line height, in about 0.8 seconds, with my 80/80 ease.
- These numbers are a starting point. A long text or a slow video can use a bigger stagger.

## How a line goes out

- A line leaves as a whole, not word by word. All words of the line move up out of the top edge of the box together.
- The next line follows a few frames later (about 4 frames in my example).
- It takes about as long as coming in, with the same ease.

## How long text stays

- With a voice-over, the text is on screen as long as the voice is speaking it. A long sentence stays longer. It comes in with the first words of the voice and leaves after the last.
- With music, text lands on a bar or a beat and stays for whole bars.
- Without either, it stays long enough to read once, calmly.

## Two sentences in a row

Sentences can follow each other directly. While the first sentence leaves, the next one is already coming in, so they overlap in time. Do not wait until the first one is gone. Both together stay within the limit of two lines.

## Text and other elements

Text and a group of other elements (logos, cards) never start at the same moment. The text comes first. The group follows while the text is settling, with a stagger.

## Playful text

For short labels and call-to-action text in a playful scene, use the same pop as the logos: scale up from about 85 percent with opacity and a subtle bounce, with a small stagger. A command that is typed live (in a terminal block) keeps its typing, inside a block that pops in with that same animation. Sentences keep the masked line reveal.

## Text types in the catalog

Group 2 of the catalog has five ways to bring a line in. Pick one per video, two at most, so the text keeps one voice. In my brand videos every title is **2.1 Kinetic**, also the titles inside other scenes (the card ring, the code scene): words fly in from the right every 0.067 s and leave left every 0.033 s with `2300 * q^3` over 0.3 s. There is no fade on the way out.

- **2.1 Kinetic (fast).** Words slide in from the right and brake exponentially into place, a little blurred, then drift and leave left. Measured curve, not 80/80.
- **2.2 Soft blur.** Words appear one by one from a soft blur, with a very slow push on the whole line.
- **2.3 Scale in.** Words come in from 145 percent to 100 percent, blurred, and leave a little smaller.
- **2.4 Masked rise.** My standard: every line has a mask, the words rise into it with a small stagger and leave upwards together. 80/80.
- **2.5 Beat phrase (fast).** One short phrase per beat, hard cuts, words appear every quarter second, and the background flips between light and the accent colour. Needs music or a clear beat.


## Text in a video that flows

- Write all the text out first and read it as one story. Every line builds on the one before and the last line says what to do (a URL, a name).
- A text scene starts only when the scene before it has left. Use a delay (`dl`) so its first word is not hanging in view while the other scene is still moving out. See `render-pipeline.md`.
- A second line may start 0.5 s after the first. Set it as a line delay on the title, and hold the whole text a little longer so the second line is still readable.
- Keep a line short enough to read in about a second and a half. If a line needs more time, cut words, not speed.
- Do not repeat a claim in two places. When a line is already in a scene (a ring title, for example), the closing line says something else.
