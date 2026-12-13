# Saunae

[Download Saunae](https://github.com/ha1dcre/field-packs/raw/main/saunae/saunae.pack)

Saunae is a stereo clock-bending delay for the OP-1 Field. The clock moves through Root, Interval A, and Interval B, bending the pitch of audio already in the buffer. This is the approach that inspired the pack. [Chase Bliss Thermae](https://www.chasebliss.com/thermae)

## Install

Add `saunae.pack` as a local pack in [Open Field](https://lap0573.github.io/open-field/) and send it to the Field. Saunae targets OS 1.7.3 with Open Field base 65 or newer.

On a synth or drum patch, hold **Shift** and press **T3**, then pick **SAUNAE**. It is also available in the master FX picker.

On the effect screen, press **Shift + Help** to open or close the guide. Turn **Blue** to browse. **Help** opens the Field’s own help.

## Play

| Knob | Turn | Shift + turn | Click |
| --- | --- | --- | --- |
| Blue | Base echo time | Step rate | Toggle Auto and Manual |
| Ochre | Interval A, ±12 semitones | Regen | Steady / pitched echo |
| Grey | Interval B, ±12 semitones | Glide | Advance one step |
| Red | Dry/wet mix | Tone | |

**Auto** follows the Field tempo. With Tape playing, Saunae aligns the sequence to the Tape position. In **Manual**, click **Grey** to advance through Root, A, and B. Grey also advances the active step during Auto. Click **Ochre** for a steady delay at Root. Your intervals stay set. Click again to rejoin the current step, or click Grey to advance and bring the pitch changes back.

The **Time** readout shows the base delay at Root. At A and B the clock speeds up or slows down, so the timing and pitch of the echoes bend together. **Step Rate** sets how often it changes. Both settings offer divisions from a thirty-second note to a half note, including triplets and dotted eighths. The base delay tops out at about 1.48 seconds at Root. **Glide** controls the transition time between the three clock rates.

Try a short pluck at the default settings, then click Blue for Manual and play the repeats with Grey. Slower steps darken the repeats and saturate sooner. Faster steps open up the highs. Glide carries the tone change across the pitch transition. Try setting A to +1 and Glide high for a slow bend. A two-stage filter rounds off each repeat as the pitch drops. The stone for the active step glows, and its steam responds to the echo level. Record a sound with Saunae on the instrument using **Tape → REC + PLAY**. Use **Ear** resampling for the master effect.

The screen shares the other Field pedals’ lettering and digit masks. [Typeface license](../muud/LICENSE-genloss.txt).

## Effect display

![Sauna heater with the active step glowing](images/page.png)

**Time** sets the delay time at Root. **Step Rate** sets how long Root, A or B lasts in Auto. At 120 BPM, Time at 1/8 gives a 250 ms delay at Root. Step Rate at 1/2 holds each pitch for one second. In Manual, click **Grey** to step. The heater glows beneath the active steam plume. The bottom labels stay in place as the interval changes.
