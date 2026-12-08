# goast

goast is a six-voice chordal resonator for the OP-1 Field. Play a note, beat or recorded sound into it and six tuned strings, tubes or bars ring along. The voices alternate across the stereo field and share a little of their sound with the other side.

made after the Kinotone Ghosts; not affiliated with Kinotone

## Install

1. Download the pack. [Download goast](https://github.com/ha1dcre/field-packs/raw/main/goast/goast.pack)
2. Connect an OP-1 Field running OS 1.7.3 over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `goast.pack`. Send the changes, confirm on the Field and let it restart.

Hold `Shift` and press `T3` on a synth or drum sound to open the effect list. Choose **GOAST**, then press `T3` for its page. goast also works in the mixer's master effect list. A sound saved with goast plays dry on a Field without the pack.

![The strings model and the name of the chord](images/page.png)

## The knobs

| Knob | Alone | With Shift | Click |
|---|---|---|---|
| Blue | **Decay** adjusts how long the voices ring, from about 0.15 to 12 seconds | **Root** selects C through B | **Hold** sustains the voices while pressed. **Step** advances the chord. **Fifth** moves the root up a fifth. |
| Ochre | **Tone** adjusts the brightness or the bars' upper partial | **Voicing** selects close, open, wide, deep or high | **Model** selects strings, tubes or bars |
| Grey | **Chord** selects one of the twelve chords in the current set | **Excite** colours the input to the voices and adds breath to the tubes | **Set** selects Classic, Open or Dark |
| Red | **Mix** ranges from dry at 0 to wet at 100. Both are at full level at 50. | **Detune** spreads the voices by up to about 30 cents | Chooses what the blue knob press does. |

Shift-click steps backward through a choice. The four Shift values and three clicked choices are saved with the sound or master. Chord and root offsets from blue-knob presses last for the current session on that sound.

## The page

The four corners show the knob values. Hold Shift to see Root, Voicing, Excite and Detune. In the middle, each voice has its own length and movement. Strings sway over the bridge, the tubes show moving air and the bars bend at their centres. The ochre line follows the input. The name of the chord and the current modes sit below the voices. Held voices turn cyan.

![The Shift controls](images/shift.png)

![Six tubes ringing](images/tubes.png)

![Six bars ringing](images/bars.png)

![The blue knob held down](images/held.png)

## Status

v1, not yet tried on a unit

Checked in the Open Field emulator and with host tests of the sound engine.

## Credits

Page and input handling adapted from genloss by rphljng (MIT). [genloss](https://github.com/Rphljng/op1-field-packs) · [MIT licence](LICENSE-genloss.txt)

goast is an original sound engine distributed as a compiled pack. Install Open Field separately. [Open Field project](https://github.com/LaP0573/open-field)
