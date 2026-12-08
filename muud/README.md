# muud

Two channels side by side. The wet channel is a reverb, a delay or a slip (heads that read what you just played back slower, faster or backward). Next to it a micro-looper listens all the time: push the blue knob and it plays back the last moment it heard, following your playing, at tape speeds forward and backward, or stretched. A clock sets the sample rate of both at once, in musical steps, so delays grow longer and darker and a loop slows and drops in pitch. muud runs on the OP-1 Field with Open Field and OS 1.7.3, in stereo.

Made after the Chase Bliss MOOD MKII; not affiliated with Chase Bliss Audio.

## Install

1. Download the pack. [Download muud](https://github.com/ha1dcre/field-packs/raw/main/muud/muud.pack)
2. Turn on the Field and connect it over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `muud.pack`. Send the changes, confirm on the Field, and let it restart.

## Choose it

muud stands in the effect list after the stock effects. On a synth or drum sound, hold `Shift` and press `T3` to open the list, turn to **MUUD** and press `T3` again for its page. It works on the master too (the mixer's effect list). It takes the spring's place in the sound: of the stock effects, the spring reverb is closest to a pedal whose wet channel is a reverb first. A sound saved with muud plays dry on a Field without the pack.

![muud's page while playing: the reverb's rings and drops, the looper listening](images/page.png)

## The knobs

| Knob | Alone | With shift | Clicked | Pushed down |
|---|---|---|---|---|
| Blue | **Time**: reverb decay, delay time (15 ms to 1 s) or slip grain (25 to 330 ms) | **Clock**: the sample rate of both channels: 1/4, 1/3, 1/2, 2/3, 3/4 or full | - | **Loop**: catches the last `length` and plays it; a short push lets it go; held down while it plays, overdub |
| Ochre | **Modify**: reverb damping (bright to dark), delay feedback (up to long, saturating repeats) or slip speed (-2, -1, -1/2, 1/2, 3/2, 2) | **Loop mod**: env: the loop follows (over 50) or ducks under (under 50) your playing; tape: the speed (-2, -1, -1/2, 1/2, 1, 3/2, 2); stretch: how fast it moves through the loop (0 holds a moment) | **Wet**: reverb, delay or slip | - |
| Grey | **Length**: the loop, 100 ms to 3 s (longer at a slower clock) | **Blend**: the wet channel against the loop, both full at 50 | **Loop**: env, tape or stretch | - |
| Red | **Mix**: the dry sound full up to 50, the effect full from 50 | **Tone**: a low-pass on both channels, open at 100 | **Route**: in (both hear your playing), loop>wet (the loop plays into the wet channel), wet>loop (the looper listens to the wet channel) | - |

`Shift` with a click goes one step back. Clock, loop mod, blend, tone and the three clicked choices are kept with the sound (and the master) and come back after a restart.

**The looper.** While it is not playing it listens, up to 3 s back. Push the blue knob and it plays what it heard in the last `length`, from its start. Push again briefly and the loop fades away; the looper listens again from that moment. Hold the blue knob down while a loop plays (longer than about a third of a second) and what you play is laid over the loop, the old sound a little quieter each time round, until you let go. Overdub works in env and tape, not in stretch. A new `length` takes over where the loop's seam is not near, so the loop never jumps. Changing tape speed glides like a motor; changing direction is at once.

**The clock** slows both channels together: a delay at clock 1/2 is twice as long, a loop caught at the full clock plays an octave down at 1/2. Under the full clock the sound is taken and held without filters, so it grows grainy; `tone` softens it.

Nothing in muud cuts to silence: mode changes and the loop's start and end fade over a few milliseconds, the loop's seam is crossed in a short crossfade with what was heard just before (or after) it, and the delay's repeats saturate softly instead of clipping. With mix at 100 you hear the effect alone.

## The page

The corners show the four values; hold `Shift` to see the shift values. The picture in the middle moves with what you play.

- **Left: the wet channel.** Reverb: every note bursts out as a ring and throws up drops that fall back; the rings live as long as the decay is long, a halo breathes with the reverb's tail, and all of it darkens as the damping does. Delay: a ball bounces along a floor, landing at every repeat, as far apart as the delay is long and lower each time by the feedback, with a ring at every repeat. Slip: grains fly out of the middle as fast as the heads read, or fall inward from the rim when they read backward.
- **Right: the loop** as a reel: a ring of dots one loop's length round and a hub of three spokes. Listening, a blue sweep goes round in the time of `length` and leaves what it heard as dots. Caught, the reel jolts, flashes white and throws sparks; then the ring turns under a head at the top at the loop's own pace and the hub spins with the tape speed (the other way backward, slowly in stretch, where the ring smears). Overdubbing, the ring throbs red and the head sprays red sparks; let go, it darkens away.
- **Between them: the route.** Dots falling between the two (in), running into the wet channel (loop>wet) or into the loop (wet>loop).
- **Under them: the clock**, six steps. Under the full clock the whole picture stutters (it holds still, then jumps), stands on a coarser grid of bigger pixels and tears sideways; the slower the clock, the more.
- **Bottom: the modes.** Wet mode, loop mode (OVERDUB while laying over) and route; OFF when the effect is switched off.

The page keeps its picture from frame to frame and paints only what moves, so it costs the Field less than a page drawn whole.

![A loop caught: the reel turning under the head](images/loop.png)

![The page with shift held: clock, loop mod, blend and tone](images/shift.png)

![Delay: the ball bouncing at every repeat](images/delay.png)

![Delay at a slower clock: the picture stutters on a coarser grid](images/clock.png)

## Status

v1, not yet tried on a unit. Checked in the Open Field emulator and with host tests of the sound engine.

## Credits

Page and input handling adapted from [genloss](https://github.com/Rphljng/op1-field-packs) by rphljng (MIT); its licence is in [LICENSE-genloss.txt](LICENSE-genloss.txt). The sound engine is muud's own, written from public descriptions of the MOOD MKII only.

muud is distributed as a compiled pack. Install Open Field separately. [Open Field project](https://github.com/LaP0573/open-field)
