# Meet Water

[Download Meet Water](https://github.com/ha1dcre/field-packs/raw/main/meet-water/meet-water.pack)

Meet Water is a stereo Field effect that runs random pitch drift and a touch-sensitive low-pass gate into a dark, progressively filtered delay. The design takes inspiration from [Shallow Water](https://fairfieldcircuitry.com/products/shallow-water) and [Meet Maude](https://fairfieldcircuitry.com/products/meet-maude).

## Install

Add `meet-water.pack` as a local pack in [Open Field](https://lap0573.github.io/open-field/) and send it to the Field. This build targets OS 1.7.3 and Open Field base 65 or newer.

On a synth or drum patch, hold **Shift** and press **T3**, then pick **MEET WATER**. The effect also appears in the master FX picker.

On the effect screen, press **Shift + Help** to open or close the guide. Turn **Blue** to browse. **Help** opens the Field’s own help.

## Play

The two left knobs shape Water, and the two right knobs shape Echo.

| Knob | Turn | Shift + turn | Click |
| --- | --- | --- | --- |
| Blue | Water drift depth | Water Tape amount | Water on/off |
| Ochre | Gate or Rate | Damp or Rate | Switch Gate / Rate |
| Grey | Echo time | Echo tone | Echo on/off |
| Red | Echo repeats | Echo input drive | Switch between Repeats and global Mix |

Click Blue and Grey to turn either stage on or off. With both on, **Water into Echo** sends Water into the delay and blends the Water sound with the repeats. With both off, **Dry** passes the input through. Click Red to adjust the dry/wet mix for the whole effect. Click Red again to return to Repeats.

Click **Ochre** and turn it for Rate. Click it again to return to Gate. Hold Shift and turn Blue for Tape. Shift + click Ochre switches Shift + Ochre between Damp and Rate. Tape increases wow, flutter, saturation and filtered hiss, adds a low-mid bump, and narrows the bandwidth. Rate controls how often the pitch wanders. Drift sets how far it moves, and Damp takes it from quick bends to slow glides. Gate darkens and softens quieter playing and tails, even on a worn tape setting. Start with Mix around 75%, Tape around 70%, Drift around 30% and Damp around 50%. With Water active, Mix blends the clean and filtered sound at the same moving read head.

Above 60%, Tape narrows the playback bandwidth. Around 85–100%, the pitch sways and flutters more, and short snags jerk the pitch and dip the level and treble as you play. A faint hiss remains in the gaps. To hear the full effect, turn Mix up to 100%.

The aqua waves respond to the input level. The amber echoes light up with the delay tail.

Echo has its own slow, irregular pitch movement. Strong repeats open the filter and the tail gets darker as it fades. With Echo off, new Water phrases stay out of the delay. Drive feeds the echo compressor, and Tone shapes the sound again on each repeat. Higher Repeats can build into sustained feedback. T3 bypass lets the existing echoes fade while the dry signal passes through.

Shift + Grey click switches between free and synced echo time. In free mode, Grey sets about 40 to 900 ms. In sync mode, Grey selects subdivisions from a thirty-second note to a half note, including triplet and dotted settings. The screen shows the delay in milliseconds. The longest synced delay is about 1.48 seconds.

For a quick check, play quiet and loud notes in Water mode and listen for the filter opening on the louder notes. Then switch to Both and raise Repeats to hear the tail get darker as it fades. Record the synth or drum effect with **Tape → REC + PLAY**. Use **Ear** resampling if you picked the effect on the master bus.

The screen shares the other Field pedals’ lettering and digit masks. [Typeface license](../muud/LICENSE-genloss.txt).

## Effect display

![Water and Echo on the effect screen](images/page.png)

The water traces follow your playing and briefly show adjustments to Drift, Tape, Rate, Gate and Damp. The amber Echo arcs follow the repeats.
