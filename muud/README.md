# muud

Two channels side by side. The wet channel is a reverb, a delay or a slip (heads that read what you just played back slower, faster or backward). Next to it a micro-looper listens all the time: push the blue knob and it plays back the last moment it heard, following your playing, at tape speeds forward and backward, or stretched. A clock sets the sample rate of both at once, in musical steps, so delays grow longer and darker and a loop slows and drops in pitch. muud runs on the OP-1 Field with Open Field and OS 1.7.3, in stereo.

Made after the Chase Bliss MOOD MKII; not affiliated with Chase Bliss Audio.

## Install

1. Download the pack. [Download muud](https://github.com/ha1dcre/field-packs/raw/main/muud/muud.pack)
2. Turn on the Field and connect it over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `muud.pack`. Send the changes, confirm on the Field, and let it restart.

## Choose it

muud stands in the effect list after the stock effects. On a synth or drum sound, hold `Shift` and press `T3` to open the list, turn to **MUUD** and press `T3` again for its page. It works on the master too (the mixer's effect list). It takes the spring's place in the sound: of the stock effects, the spring reverb is closest to a pedal whose wet channel is a reverb first. A sound saved with muud plays dry on a Field without the pack.

![muud's page while playing: the radio sings with the reverb's rings, the record player listens](images/page.png)

On the effect screen, press **Shift + Help** to open or close the guide. Turn **Blue** to change pages. **Help** opens the Field’s own help.

## Gain Settings

On the effect screen, press **Shift + Help**. Turn **Red** left for **Classic** or right for **Balanced**. The underlined mode applies immediately and is saved with the sound or master. Press **Shift + Help** again to return. Turn **Blue** to browse the rest of the guide.

Classic is the default and preserves the original levels. Balanced shares the output level between the live signal and the loop, which smooths catches and releases. Mix 100 stays fully wet in Muud. With Mix and Blend at 100, releasing the loop fades to silence.

![Gain Settings with Balanced selected](images/gain.png)

## The knobs

| Knob | Alone | With shift | Clicked | Pushed down |
|---|---|---|---|---|
| Blue | **Time**: reverb decay, delay time (15 ms to 1 s) or slip grain (25 to 330 ms) | **Clock**: the sample rate of both channels: 1/4, 1/3, 1/2, 2/3, 3/4 or full | - | **Loop**: catches the last `length` and plays it; a short push lets it go; held down while it plays, overdub |
| Ochre | **Modify**: reverb damping (bright to dark), delay feedback (up to long, saturating repeats) or slip speed (-2, -1, -1/2, 1/2, 3/2, 2) | **Loop mod**: env: the loop follows (over 50) or ducks under (under 50) your playing; tape: the speed (-2, -1, -1/2, 1/2, 1, 3/2, 2); stretch: how fast it moves through the loop (0 holds a moment) | **Wet**: reverb, delay or slip | - |
| Grey | **Length**: the loop, 100 ms to 3 s (longer at a slower clock) | **Blend**: the wet channel against the loop, both full at 50 in Classic and equally blended in Balanced | **Loop**: env, tape or stretch | - |
| Red | **Mix**: the dry sound full up to 50, the effect full from 50 | **Tone**: a low-pass on both channels, open at 100 | **Route**: in (both hear your playing), loop>wet (the loop plays into the wet channel), wet>loop (the looper listens to the wet channel) | - |

`Shift` with a click goes one step back. Clock, loop mod, blend, tone and the three clicked choices are kept with the sound (and the master) and come back after a restart.

**The looper.** While it is not playing it listens, up to 3 s back. Push the blue knob and it plays what it heard in the last `length`, from its start. Push again briefly and the loop fades away; the looper listens again from that moment. Hold the blue knob down while a loop plays (longer than about a third of a second) and what you play is laid over the loop, the old sound a little quieter each time round, until you let go. Overdub works in env and tape, not in stretch. A new `length` takes over where the loop's seam is not near, so the loop never jumps. Changing tape speed glides like a motor; changing direction is at once.

**The clock** slows both channels together: a delay at clock 1/2 is twice as long, a loop caught at the full clock plays an octave down at 1/2. Under the full clock the sound is taken and held without filters, so it grows grainy; `tone` softens it.

Nothing in muud cuts to silence: mode changes and the loop's start and end fade over a few milliseconds, the loop's seam is crossed in a short crossfade with what was heard just before (or after) it, and the delay's repeats saturate softly instead of clipping. With mix at 100 you hear the effect alone.

## The page

The corners show the four values; hold `Shift` to see the shift values. In the middle two friends play what you play.

- **Left: the radio, the wet channel.** A cheerful radio with a face and an antenna. Its speaker pumps with the wet sound and its mouth sings with it; every note you play makes it squash and spring back. Reverb: rings grow out of the radio and fade as long as the decay is long, darker the more it is damped. Delay: a note hops up from its head and lands at every repeat, each hop lower by the feedback. Slip: sparkles fly out of it as fast as the heads read, or fall back into it when they read backward. `modify` lowers its eyelids, `tone` pulls out its antenna and lights its tip. Switched off, it sleeps.
- **Right: the record player, the looper.** While it listens, the record stands and the lamp glows blue with your playing. Catch a loop and the arm swings over and the needle drops: the record spins at the loop's speed (backward the other way, in stretch slower and wobbling), and a white head goes round the record from the loop's start (the mark at the top) to where it plays. Overdubbing, the label, the head and the lamp turn red. Let the loop go and the arm lifts and the record runs down to a stop.
- **Between them: the route**, a small arrow that stands still: both ways out (in), to the radio (loop>wet) or to the record player (wet>loop).
- **Under them: the clock**, six steps. Under the full clock the whole picture stutters (it holds still, then jumps) and stands on a coarser grid; the radio's side also gets bigger pixels and tears sideways. The slower the clock, the more.
- **Bottom: the modes.** Wet mode, loop mode (OVERDUB while laying over) and route; OFF when the effect is switched off.

The page keeps its picture from frame to frame and paints only the parts that changed, so it costs the Field less than a page drawn whole.

![A loop caught: the needle down, the record turning](images/loop.png)

![The page with shift held: clock, loop mod, blend and tone](images/shift.png)

![Delay: a note hopping on the radio at every repeat](images/delay.png)

![Delay at a slower clock: the picture stutters on a coarser grid](images/clock.png)

## Status

The v2 fixes were checked on the OP-1 Field and in the emulator. Host tests cover save retries and compare the audio output with v1.

## Credits

Page and input handling adapted from [genloss](https://github.com/Rphljng/op1-field-packs) by rphljng (MIT); its licence is in [LICENSE-genloss.txt](LICENSE-genloss.txt). The sound engine is muud's own, written from public descriptions of the MOOD MKII only.

muud is distributed as a compiled pack. Install Open Field separately. [Open Field project](https://github.com/LaP0573/open-field)

The Classic and Balanced builds were checked on the OP-1 Field.
