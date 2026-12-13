# goast

goast is a six-voice chordal resonator for the OP-1 Field. Play a note, beat or recorded sound into it and six tuned strings, tubes or bars ring along. Every hit and note sets the whole chord ringing, even when the notes you play are not in it, and quiet playing is lifted so that it still rings. You hear the ring of the voices, not a copy of your sound, so at mix 50 the chord sits clearly next to the dry sound. A ceiling that follows your playing keeps the ring from jumping out on a matching note and keeps the sum in range. The voices alternate across the stereo field and share a little of their sound with the other side.

made after the Kinotone Ghosts; not affiliated with Kinotone

## Install

1. Download the pack. [Download goast](https://github.com/ha1dcre/field-packs/raw/main/goast/goast.pack)
2. Connect an OP-1 Field running OS 1.7.3 over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `goast.pack`. Send the changes, confirm on the Field and let it restart.

Hold `Shift` and press `T3` on a synth or drum sound to open the effect list. Choose **GOAST**, then press `T3` for its page. goast also works in the mixer's master effect list. A sound saved with goast plays dry on a Field without the pack.

![The ghost choir in strings hats under the chord's sign](images/page.png)

On the effect screen, press **Shift + Help** to open or close the guide. Turn **Blue** to change pages. **Help** opens the Field’s own help.

## The knobs

| Knob | Alone | With Shift | Click |
|---|---|---|---|
| Blue | **Decay** adjusts how long the voices ring, from about 0.3 to 16 seconds | **Root** selects C through B | **Hold** sustains the voices while pressed. **Step** advances the chord. **Fifth** moves the root up a fifth. |
| Ochre | **Tone** adjusts the brightness or the bars' upper partial | **Voicing** selects close, open, wide, deep or high | **Model** selects strings, tubes or bars |
| Grey | **Chord** selects one of the twelve chords in the current set | **Excite** colours the input, drives it harder into the voices and adds more of the noise that rings them | **Set** selects Classic, Open or Dark |
| Red | **Mix** ranges from dry at 0 to wet at 100. Both are at full level at 50. | **Detune** spreads the voices by up to about 30 cents | Chooses what the blue knob press does. |

Shift-click steps backward through a choice. The four Shift values and three clicked choices are saved with the sound or master. Chord and root offsets from blue-knob presses last for the current session on that sound.

## The page

The four corners show the knob values. Hold Shift to see Root, Voicing, Excite and Detune. In the middle, a choir of six little ghosts sings the six voices, the lowest notes the biggest ghosts. Each ghost floats up and opens its mouth as far as its voice rings: it stretches as it shoots up and squashes as it settles. A loud voice shuts its ghost's eyes happily and, with Excite up, makes it blush. The model sets the hats: blue top hats for strings, ochre pipes that puff rings for tubes and red mortarboards for bars. A hard hit can toss a hat in the air. Tone turns the ghosts from warm to cool white, Mix makes them more solid and Detune lets them sway out of line. Their shadows glow ochre with the input. The chord's name hangs above them on a sign that swings when the chord changes.

While the voices are held, all six sing a long "ooo" with their eyes shut, glowing cyan and swaying together. With Step or Fifth, each press makes them hop one after another, higher for Fifth. The current modes sit at the bottom. Switched off, the ghosts sleep.

![The Shift controls](images/shift.png)

![Tubes: ochre pipes puffing rings](images/tubes.png)

![Bars: red mortarboards](images/bars.png)

![The blue knob held down: the choir sings](images/held.png)

## Status

The v2 fixes were checked on the OP-1 Field and in the emulator. Host tests cover save retries and compare the audio output with v1.

## Credits

Page and input handling adapted from genloss by rphljng (MIT). [genloss](https://github.com/Rphljng/op1-field-packs) · [MIT licence](LICENSE-genloss.txt)

goast is an original sound engine distributed as a compiled pack. Install Open Field separately. [Open Field project](https://github.com/LaP0573/open-field)

Step and Fifth offsets follow the sound or master when you save and recall it. Earlier saved sounds start with both offsets at zero.
