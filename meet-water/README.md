# meet water

[Download meet water](https://github.com/ha1dcre/field-packs/raw/main/meet-water/meet-water.pack)

meet water is a stereo effect for the OP-1 Field. Water adds random pitch drift, cassette wear and a touch-sensitive filter. Echo adds dark, progressively filtered repeats. Each side can run on its own, or Water can feed Echo.

Inspired by Fairfield Circuitry’s [Shallow Water](https://fairfieldcircuitry.com/products/shallow-water) and [Meet Maude](https://fairfieldcircuitry.com/products/meet-maude).

![Aqua Water traces and amber Echo arcs on the effect screen](images/page.png)

## Install and open

1. With OS 1.7.3 and Open Field base 65 or newer, connect the Field over USB and choose **Connect** in the [Open Field installer](https://lap0573.github.io/open-field/).
2. Under **Packs**, use **+** to add `meet-water.pack`. Send the changes, confirm on the Field and let it restart.
3. On a synth or drum sound, press `Shift` + `T3`, pick **MEET WATER**, and confirm with `T3`. You can also find it in the master FX picker.

On the effect screen, press `Shift` + `Help` to open the guide. Turn `blue` to browse and press the same shortcut again to close it. `Help` opens the Field’s own help.

## Processing load

Version 3 reduces peak CPU use when the stereo echo wraps around its buffer, when you change Time and when you switch bypass. The controls and routing stay the same.

## Knobs and routing

The two left knobs shape Water, and the two right knobs shape Echo.

| Knob | Turn | Click | Shift + turn |
| --- | --- | --- | --- |
| `blue` | Drift depth | Water on/off | Tape wear |
| `ochre` | Gate or Rate | Switch Gate / Rate | Damp or Rate |
| `grey` | Echo time | Echo on/off | Echo tone |
| `red` | Repeats or Mix | Switch Repeats / Mix | Echo input drive |

Click `blue` or `grey` to turn either side on or off. **Water into Echo** means both sides are on and Water feeds the delay. **Dry** means both are off. When you want more of the complete effect, click `red`, turn it to set **Mix**, then click it again to return to **Repeats**.

### Shift + click

- `ochre` switches Shift + turn between Damp and Rate.
- `grey` switches Echo Time between Free and Sync.

## Try Water on its own

1. Leave Water on and click `grey` to switch Echo off.
2. Set Mix to about 75%, then hold `Shift` and turn `blue` to set Tape around 70%. Turn `blue` on its own to set Drift around 30%.
3. Play the same short phrase softly and then loudly. Turn `ochre` with **Gate** showing. The filter opens on louder notes and darkens quieter notes and tails.
4. Click `ochre` to switch to **Rate**. Turn it to set how often the pitch wanders. **Drift** sets how far the pitch moves, and **Damp** smooths the movement from quick bends into slower glides.

Above 60%, Tape narrows the playback bandwidth. Around 85–100%, the pitch sways and flutters more, and short snags jerk the pitch and dip the level and treble as you play. A faint hiss remains in the gaps. To hear the full effect, turn Mix up to 100%.

## Add Echo

1. Click `grey` to turn Echo on. Leave Water on to feed the worn-tape sound into the delay, or click `blue` to hear Echo alone.
2. Turn `grey` to set Time, and turn `red` with **Repeats** showing to add feedback.
3. Hold `Shift` and turn `grey` for darker repeats. Hold `Shift` and turn `red` to push the echo into compression.

Echo has its own slow, irregular pitch movement. Strong repeats open the filter and the tail gets darker as it fades. With Echo off, new Water phrases stay out of the delay. Drive feeds the echo compressor, and Tone shapes the sound again on each repeat. Higher Repeats can build into sustained feedback. T3 bypass lets the existing echoes fade while the dry signal passes through.

Hold `Shift` and click `grey` to switch between Free and Sync. In Free, `grey` sets about 40 to 900 ms. In Sync, it selects subdivisions from a thirty-second note to a half note, including triplet and dotted settings. The screen shows the delay in milliseconds. The longest synced delay is about 1.48 seconds.

## Read the display

The aqua waves follow your playing and briefly show adjustments to Drift, Tape, Rate, Gate and Damp. The amber arcs follow the repeats. Check the routing on screen before turning the knobs so you can see which side is producing the sound.

## Record to Tape

With meet water selected on a synth or drum sound, switch to `Tape`, choose a destination track and position, then hold `REC` and press `PLAY`. Press `STOP` to end the take. For the master effect, use the Field’s **Ear** input to resample the master output.

## Credits

The screen shares the other Field pedals’ lettering and digit masks. [Typeface license](https://github.com/ha1dcre/field-packs/blob/main/muud/LICENSE-genloss.txt).
