# ward

An effect with two channels that listen to what you play. **Glitch** grabs a fragment of each note and repeats it, stutters it and turns it around. **Freeze** holds a grain of the sound as a drone under it. An envelope follower hears the notes start, so both channels follow your playing with no tempo to set. ward runs on the OP-1 Field with Open Field and OS 1.7.3, in stereo.

Made after the Chase Bliss Onward; not affiliated with Chase Bliss Audio.

## Install

1. Download the pack. [Download ward](https://github.com/ha1dcre/field-packs/raw/main/ward/ward.pack)
2. Turn on the Field and connect it over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `ward.pack`. Send the changes, confirm on the Field, and let it restart.

## Choose it

ward stands in the effect list after the stock effects. On a synth or drum sound, hold `Shift` and press `T3` to open the list, turn to **WARD** and press `T3` again for its page. It takes the delay's place in the sound (it rides the delay, the stock effect closest to it: both keep a buffer of what you played and play it back).

![ward's page with a fragment repeating and a grain frozen](images/page.png)

## The knobs

| Knob | Alone | With shift | Clicked | Pressed and held |
|---|---|---|---|---|
| Blue | **Size**: how long a fragment and a grain are, from a short blip to a second | **Sense**: how soft a note may be and still be heard as a start | - | **Grab**: catches the sound now and holds both channels until you let go |
| Ochre | **Sustain**: how long the repeats and the drone last; at the top they hold | **Octave**: a second voice on the repeats, an octave down (under 50) or up (over 50) | **Fade**: slow, mid or fast swell of the freeze | - |
| Grey | **Error**: how much goes wrong | **Texture**: under 50 a bit crusher, over 50 a soft drive | **Type** of error: timing, condition or vector | - |
| Red | **Mix**: dry and wet; at 50 both are full, past it the dry goes down | **Blend**: glitch alone (0), both (50) or freeze alone (100) | **Animate**: off, vibrato or chorus | - |

`Shift` with a click goes one step back. Sense, octave, texture, blend and the three clicked choices are kept with the sound (and the master) and come back after a restart.

**The errors.** *Timing* cuts repeats short and plays them from anywhere in the fragment, and makes the freeze's grain jump. *Vector* turns repeats around and changes their speed (half or double). *Condition* lets repeats come a little weaker, and the wet sound dips now and then, a few milliseconds down and back, deeper (5 dB at the most) and more often the higher the error; its level wanders. No error makes the sound stop.

Each repeat starts where the note starts and fades into the next one, so the repeats join without a gap, also where an error cuts one short or a new note takes over.

## The page

The corners show the four values; hold `Shift` to see the shift values.

- **Top: the glitch.** The box is the fragment, its peaks drawn inside. The blue bracket under it is the part that repeats, its arrow the way it plays and dots its speed. The red line is the head. Ochre dots count the repeats; a red line under the box shows a new fragment being recorded.
- **Middle: the freeze.** The ring is the grain, its spokes its peaks, the ochre frost how loud the drone is. The ring turns red from the top while a new grain is recorded; the old grain fades as a dim ring, and with animate the ring sways.
- **Left: the input.** The level of what you play, the blue mark the sense threshold; it flashes when a note start is heard.
- **Right: the mix.** The red fader.
- **Bottom: the modes.** The error type, the fade (or HELD while you grab) and the animate mode; OFF when the effect is switched off.

![The page with shift held: sense, octave, texture and blend](images/shift.png)

![Grabbed: the repeat and the grain hold](images/grab.png)

## Status

v1. An earlier build of v1 was tried on a unit; this build is checked in the Open Field emulator and with host tests of the sound engine.

## Credits

Page and input handling adapted from [genloss](https://github.com/Rphljng/op1-field-packs) by rphljng (MIT); its licence is in [LICENSE-genloss.txt](LICENSE-genloss.txt). The sound engine is ward's own, written from public descriptions of the Onward only.

ward is distributed as a compiled pack. Install Open Field separately. [Open Field project](https://github.com/LaP0573/open-field)
