# saunae

[Download saunae](https://github.com/ha1dcre/field-packs/raw/main/saunae/saunae.pack)

saunae is a tempo-synced stereo delay for the OP-1 Field. It moves through Root and two pitch intervals. Changing the delay clock bends the echoes already in the buffer.

Inspired by the [Chase Bliss Thermae](https://www.chasebliss.com/thermae).

![Sauna heater with the active step glowing](images/page.png)

## Install and open

1. With OS 1.7.3 and Open Field base 65 or newer, connect the Field over USB and choose **Connect** in the [Open Field installer](https://lap0573.github.io/open-field/).
2. Under **Packs**, use **+** to add `saunae.pack`. Send the changes, confirm on the Field and let it restart.
3. On a synth or drum sound, press `Shift` + `T3`, pick **SAUNAE**, and confirm with `T3`. You can also find it in the master FX picker.

On the effect screen, press `Shift` + `Help` to open the guide. Turn `blue` to browse and press the same shortcut again to close it. `Help` opens the Field’s own help.

## Knobs and shortcuts

| Knob | Turn | Click | Shift + turn |
| --- | --- | --- | --- |
| `blue` | Delay Time at Root | Auto / Manual | Step Rate |
| `ochre` | Interval A, ±12 semitones | Steady / pitched echo | Regen |
| `grey` | Interval B, ±12 semitones | Advance one step | Glide |
| `red` | Dry/wet Mix | — | Tone |

![The shift controls show Step Rate, Regen, Glide and Tone](images/shift.png)

## Hear the two intervals

1. Click `blue` to choose **Manual**. Play one short note on a synth or drum sound.
2. Click `grey` while the repeats are still audible to cycle **Root → A → B → Root**. Turn `ochre` or `grey` to change the pitch of A or B.
3. Hold `Shift` and turn `grey` up to hear the pitch sweep between steps. Try A at +1 semitone and a longer Glide for a small bend.
4. Click `ochre` to hold the delay at Root. Your intervals stay set. Click `ochre` again to rejoin the pitch cycle, or click `grey` to advance and bring the pitch changes back.

## Time, Step Rate and Tape sync

- **Time** is the delay between repeats at Root. Set it by turning `blue`. At A and B, the clock speeds up or slows down, so the pitch and spacing of the echoes change together.
- **Step Rate** is how long Root, A or B lasts in Auto. Set it with `Shift` + turn `blue`. In Manual, you decide when the step changes with a `grey` click.
- **Glide** is how long the clock takes to move from one step’s pitch to the next.

At 120 BPM with Time at 1/8, the delay at Root is 250 ms. With Step Rate at 1/2, each pitch lasts one second in Auto. Both settings offer divisions from a thirty-second note to a half note, including triplets and dotted eighths. The delay tops out at about 1.48 seconds at Root.

Click `blue` for Auto to follow the Field tempo. With Tape running, Auto aligns the step cycle to Tape position. Clicking `grey` also advances the active step in Auto.

## Shape the repeats and read the heater

Hold `Shift` and turn `ochre` to let repeats circulate longer with **Regen**. Use `Shift` + turn `red` to round off the repeats with **Tone**. Lower pitch steps darken the repeats and reach saturation sooner. Higher steps open up the highs and shorten the delay.

The stone for the active step glows. Its steam follows the echo level, so you can see which pitch is active even when the tail gets quiet.

## Record to Tape

With saunae selected on a synth or drum sound, switch to `Tape`, choose a destination track and position, then hold `REC` and press `PLAY`. Press `STOP` to end the take. For the master effect, use the Field’s **Ear** input to resample the master output.

## Credits

The screen shares the other Field pedals’ lettering and digit masks. [Typeface license](https://github.com/ha1dcre/field-packs/blob/main/muud/LICENSE-genloss.txt).
