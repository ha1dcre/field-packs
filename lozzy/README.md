# lozzy

An effect that eats the sound the way a low-bitrate MP3 does. lozzy codes the mid signal with a transform codec like MP3's: each frame of 1024 samples is turned into 512 frequency lines, lines under a masking threshold are thrown away and the rest are quantised coarsely. Loss raises the threshold and narrows the top, from 16 kHz at 10 to 11 kHz at 30 and about 4 kHz at 90. At low loss it sounds like a cheap MP3. At high loss it is the underwater wash of a 32 kbps stream: warbling partials and holes that come and go, with pre-echo before hits. Nothing is bitcrushed. The stereo image narrows and collapses toward mono. Packets can drop, repeat or lose groups of lines. A freeze holds the sound going into the codec. The codec runs one frame behind (34.8 ms), and the dry sound is delayed to match. lozzy runs on the OP-1 Field with Open Field and OS 1.7.3, in stereo.

Made after the Chase Bliss × Goodhertz Lossy; not affiliated with Chase Bliss Audio or Goodhertz.

## Install

1. Download the pack. [Download lozzy](https://github.com/ha1dcre/field-packs/raw/main/lozzy/lozzy.pack)
2. Turn on the Field and connect it over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `lozzy.pack`. Send the changes, confirm on the Field, and let it restart.

## Choose it

lozzy stands in the effect list after the stock effects. On a synth or drum sound, hold `Shift` and press `T3` to open the list, turn to **LOZZY** and press `T3` again for its page. It works on the master too (the mixer's effect list). It takes the delay's place in the sound. A sound saved with lozzy plays dry on a Field without the pack. Sounds saved with lozzy while it stood on phone (before this version) come back with phone switched off; pick lozzy on them again.

![lozzy's page while playing: an MP3 player dancing, its spectrum on the screen, earbuds on their cables](images/page.png)

On the effect screen, press **Shift + Help** to open or close the guide. Turn **Blue** to change pages. **Help** opens the Field’s own help.

## The knobs

| Knob | Alone | With shift | Clicked | Pressed and held |
|---|---|---|---|---|
| Blue | **Loss**: how small the bit budget is. At 0 nothing is lost. From 10 the sound is plainly MP3-coded. At 100 only the loudest lines under 4 kHz survive, washing in and out | **Speed**: the packets' frame, from 46 ms (slow) to 11.6 ms (fast) | - | **Freeze**: holds the sound going into the codec, which keeps coding it (the red click chooses how) |
| Ochre | **Filter**: the codec's bandwidth, from 500 Hz to fully open at 100 | **Global**: the level into the codec, -12 dB to +12 dB, into a limiter | **Kind**: standard, inverse (only what the codec throws away) or phase (groups of lines turn over) | - |
| Grey | **Packets**: how often a frame's packet is lost, up to 60% of the frames | **Jitter**: thresholds that shimmer, frames of shaken lengths, losses in bursts, phase turns | **Packets** mode: drop (the frame comes in faint), repeat (the lines heard just before, in place of the lost ones) or bands (groups of lines drop out on their own) | - |
| Red | **Mix**: the sound as it came at 0, the codec alone at 100 | **Gate**: lines under a level fall silent; off at 0 | **Hold**: moment (frozen while held), latch (a press freezes, the next lets go) or follow (as latch, the held sound slowly follows your playing) | - |

`Shift` with a click goes one step back. Speed, global, jitter, gate and the three clicked choices are kept with the sound (and the master) and come back after a restart.

A lost packet never cuts to silence. A dropped frame comes in faint, with the lowest lines louder, and the codec's overlapping windows fade it in and out, so a drop sounds like the codec and not like a dropout. A repeated frame stands in the way a decoder hides a lost packet: it replays the lines heard just before, turned on so a held tone carries on. It gives way at once to a new note's start or end, and after 23 ms of lost packets in a row the playing comes back. In bands mode the loudest group of lines always stays. With mix at 100 you hear the codec alone (the wet-only sound).

## The page

The corners show the four values. Hold `Shift` to see Speed, Global, Jitter and Gate. The held page updates the animation every frame and refreshes the corners as their values change.

In the middle a chunky MP3 player dances to what you play: it bobs softly on the beat of your notes with a gentle squash, sways, and its earbuds swing on their cables and pulse with the level, sound rings going out of them. It comes to rest while frozen and when the effect is switched off.

- **The screen.** A little face that squints as loss rises. Under it ten spectrum bars from the codec's lines, low to high: each as tall as its lines are loud, in steps as coarse as their bits are few. A group of lines that falls silent leaves a hole in the row (in bands mode they drop out); the bars above the cut, the filter's or the narrower top a high loss keeps, are gone. The bars move on at the pace of speed, shaken by jitter. At the bottom the bit rate (from loss) and the track's time.
- **Packets.** A dropped packet blinks the screen dark. A repeated one makes the player skip like an old anti-skip buffer: it leans back, SKIP flashes and the time jumps back.
- **Freeze.** The HOLD switch on the player's right side slides over (orange), a lock shows on the screen and the screen stands still.
- **Bottom: the modes.** Kind, packets mode and hold (FROZEN while frozen); OFF when the effect is switched off.

![The page with shift held: speed, global, jitter and gate](images/shift.png)

![Frozen: HOLD slid over, a lock on the screen](images/frozen.png)

## Status

The v2 fixes were checked on the OP-1 Field and in the emulator. Host tests cover save retries and compare the audio output with v1.

## Credits

Page and input handling adapted from [genloss](https://github.com/Rphljng/op1-field-packs) by rphljng (MIT); its licence is in [LICENSE-genloss.txt](LICENSE-genloss.txt). The sound engine is lozzy's own, written from public descriptions of the Lossy only.

lozzy is distributed as a compiled pack. Install Open Field separately. [Open Field project](https://github.com/LaP0573/open-field)

Set Mix to 0 for direct dry monitoring. Above 0, the dry signal is delayed to match the processed signal.
