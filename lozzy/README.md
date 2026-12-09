# lozzy

An effect that eats the sound the way a low-bitrate codec does. lozzy codes the mid signal through a sixteen-band filterbank. Even a little loss is plainly lossy: each band's level is coded in coarse steps, from about 5 dB at low loss to 11 dB at full loss, held for the frame and eased from one to the next, and at higher loss only the strongest parts of each frame survive. The top narrows with loss (from 14 kHz down to 4 kHz) and flickers from frame to frame, the colour sways, the stereo image swirls and collapses toward mono, and quiet bands leave metallic holes. Nothing is crushed: the waveform itself is never rounded. Packets can drop, repeat or lose bands. A freeze holds the current colour as it is. lozzy runs on the OP-1 Field with Open Field and OS 1.7.3, in stereo.

Made after the Chase Bliss × Goodhertz Lossy; not affiliated with Chase Bliss Audio or Goodhertz.

## Install

1. Download the pack. [Download lozzy](https://github.com/ha1dcre/field-packs/raw/main/lozzy/lozzy.pack)
2. Turn on the Field and connect it over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `lozzy.pack`. Send the changes, confirm on the Field, and let it restart.

## Choose it

lozzy stands in the effect list after the stock effects. On a synth or drum sound, hold `Shift` and press `T3` to open the list, turn to **LOZZY** and press `T3` again for its page. It works on the master too (the mixer's effect list). It takes the delay's place in the sound. A sound saved with lozzy plays dry on a Field without the pack. Sounds saved with lozzy while it stood on phone (before this version) come back with phone switched off; pick lozzy on them again.

![lozzy's page while playing: six bands, the packets passing above them](images/page.png)

## The knobs

| Knob | Alone | With shift | Clicked | Pressed and held |
|---|---|---|---|---|
| Blue | **Loss**: how small the bit budget is; at 0 nothing is lost, from 10 the sound is plainly coded (narrower, swaying levels and colour, swirling stereo), at 100 only a few bands under 4 kHz survive and their levels jump in 11 dB steps | **Speed**: the codec's frame, from 46 ms (slow, smeary) to 1.5 ms (fast, buzzy) | - | **Freeze**: holds the colour as it is (how, the red click chooses) |
| Ochre | **Filter**: the codec's bandwidth, from 500 Hz to fully open at 100 | **Global**: the level into the codec, -12 dB to +12 dB, into a limiter | **Kind**: standard, inverse (only what the codec throws away) or phase (bands turn over) | - |
| Grey | **Packets**: how often a frame's packet is lost, up to 60% of the frames | **Jitter**: frames of shaken lengths, losses in bursts, phase turns | **Packets** mode: drop (the frame comes in faint), repeat (the last good frame again, in place of the lost one) or bands (bands drop out on their own) | - |
| Red | **Mix**: the sound as it came at 0, the codec alone at 100 | **Gate**: bands under a level fall silent; off at 0 | **Hold**: moment (frozen while held), latch (a press freezes, the next lets go) or follow (as latch, the held colour slowly follows your playing) | - |

`Shift` with a click goes one step back. Speed, global, jitter, gate and the three clicked choices are kept with the sound (and the master) and come back after a restart.

A lost packet never cuts to silence: a dropped frame comes in faint (the lowest band stays louder) and every change fades over a few milliseconds, so a drop sounds like the codec and not like a dropout. A repeated frame stands in the way a codec hides a lost packet: crossfaded in and out, its loop seam smoothed, at the level of what you play; it gives way at once to a new note's start, and after about 46 ms of lost packets in a row the playing comes back. In bands mode the loudest band always stays. With mix at 100 you hear the codec alone (the wet-only sound).

## The page

The corners show the four values. Hold `Shift` to see Speed, Global, Jitter and Gate. The held page updates the animation every frame and refreshes the corners as their values change.

- **Top: the packets.** One square per frame passing to the left: grey arrived, red lost, ochre repeated. A bracket over the bands while frozen.
- **Middle: the bands.** Six columns, low to high, group the sixteen audio bands. Each is built of cells: the fewer bits a band has, the fewer and coarser its cells. The thin line is the band's true level. A band that falls silent flashes red; on a lost packet the bands jolt and darken. Frozen they turn pale blue, in inverse red, while repeating ochre.
- **Left: the bit rate.** The blue column, the ochre mark the budget the loss knob sets.
- **Right: the mix.** The red fader, with the limiter's reduction beside it.
- **Bottom: the modes.** Kind, packets mode and hold (FROZEN while frozen); OFF when the effect is switched off.

![The page with shift held: speed, global, jitter and gate](images/shift.png)

![Frozen: the held colour](images/frozen.png)

## Status

v1. Checked in the Open Field emulator and with host tests of the sound engine.

## Credits

Page and input handling adapted from [genloss](https://github.com/Rphljng/op1-field-packs) by rphljng (MIT); its licence is in [LICENSE-genloss.txt](LICENSE-genloss.txt). The sound engine is lozzy's own, written from public descriptions of the Lossy only.

lozzy is distributed as a compiled pack. Install Open Field separately. [Open Field project](https://github.com/LaP0573/open-field)
