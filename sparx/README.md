# sparx

A drive that folds. Your sound is driven in stereo into a soft clip that turns, as you raise the fold, into a wavefolder of up to four stages, and then through a resonant filter (low-pass, band-pass, high-pass or notch). An envelope follower and an LFO move the filter and the fold with your playing; the LFO's right side can run ahead of its left, so the filter moves apart in stereo. Hold the blue knob for a spark: the filter flies open and the sound folds and drives harder until you let go. sparx runs on the OP-1 Field with Open Field and OS 1.7.3.

Made after the Kinotone Sparks; not affiliated with Kinotone. Its synth voice is left out.

## Install

1. Download the pack. [Download sparx](https://github.com/ha1dcre/field-packs/raw/main/sparx/sparx.pack)
2. Turn on the Field and connect it over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `sparx.pack`. Send the changes, confirm on the Field, and let it restart.

## Choose it

sparx stands in the effect list between punch and spring. On a synth or drum sound, hold `Shift` and press `T3` to open the list, turn to **SPARX** and press `T3` again for its page. It works on the master too (the mixer's effect list). It takes the nitro's place in the sound: of the stock effects, nitro, the Field's own resonant filter, is closest to a pedal whose drive and folder feed a moving filter. A sound saved with sparx plays dry on a Field without the pack.

![sparx's page while playing: the wave folding, sparks flying off it, the filter's curve under it](images/page.png)

## The knobs

| Knob | Alone | With shift | Clicked | Pushed down |
|---|---|---|---|---|
| Blue | **Drive**: the gain into the shaper, 0 to 32 dB | **Reso**: the filter's resonance, up to a long ring | - | **Spark**: held, the filter opens by up to four octaves and the sound folds and drives harder; let go, it falls back in about a quarter second |
| Ochre | **Fold**: from a soft clip (0) into a wavefolder up to four stages deep (100) | **Mod**: how far the source moves the cutoff and the fold: 50 none, above 50 it opens, below it closes | **Shape**: sine (smooth folds), tri (sharp folds) or asym (the lower half folds half as hard: even harmonics) | - |
| Grey | **Cutoff**: the filter, 30 Hz to 15 kHz | **Rate**: the LFO, 0.05 to 16 Hz | **Filter**: lp, bp, hp or notch | - |
| Red | **Mix**: the dry sound full up to 50, the effect full from 50 | **Spin**: the right LFO ahead of the left, up to half a turn | **Source**: env (the envelope follower), lfo, or both | - |

`Shift` with a click goes one step back. Reso, mod, rate, spin and the three clicked choices are kept with the sound (and the master) and come back after a restart.

**The drive and the fold.** At fold 0 the drive saturates softly; as the fold rises the clipped sound is folded back on itself, up to four and a half quarter waves deep, so louder playing and more drive give more and sharper folds. The output keeps close to the level of the dry sound as the drive and the resonance rise.

**The moves.** The envelope follower rises in a few milliseconds and falls in about a tenth of a second: with mod above 50, the filter opens and the fold deepens as you play harder. The LFO is a sine; spin sets how far its right side runs ahead of the left (half a turn at 100, so one side opens as the other closes). In both, the envelope and the LFO add up.

Nothing in sparx cuts to silence: the drive glides sample by sample, the cutoff, the fold and the output level glide from block to block, a new shape or filter comes in under a dip of about 3 ms, and the output passes a soft limiter that reaches -3 dB. With mix at 100 you hear the effect alone.

## The page

The corners show the four values; hold `Shift` to see the shift values.

- **The wave**: a wave and a half of a sine, as loud as your playing, through sparx's own shaper at the fold and shape you hear (drawn with a gentler drive, so the folds stay in sight). It flattens as the drive rises and folds over itself as the fold rises.
- **Sparks** fly off the wave's crests as you play, more the more it folds. Holding the blue knob throws a shower and an arc jumps from the wave down to the cutoff.
- **The filter's curve** under the wave, standing at the cutoff you hear: it moves with the envelope and the LFO. With spin, a second, red curve shows the right side.
- **The moves**, at the bottom: the LFO's left (blue) and right (red) on a line, and the envelope as an ochre bar.
- **The modes** under the picture: shape, filter and source (SPARK while the blue knob is held); OFF when the effect is switched off.

The page keeps its picture from frame to frame and paints only what moves, so it costs the Field less than a page drawn whole.

![Folded hard through the band-pass, moved by the envelope and the LFO](images/fold.png)

![The spark held: an arc from the wave to the opened filter](images/spark.png)

![The page with shift held: reso, mod, rate and spin](images/shift.png)

## Status

v1. Checked in the Open Field emulator and with host tests of the sound engine.

## Credits

Page and input handling adapted from [genloss](https://github.com/Rphljng/op1-field-packs) by rphljng (MIT); its licence is in [LICENSE-genloss.txt](LICENSE-genloss.txt). The sound engine is sparx's own, written from public descriptions of the Sparks only.

sparx is distributed as a compiled pack. Install Open Field separately. [Open Field project](https://github.com/LaP0573/open-field)
