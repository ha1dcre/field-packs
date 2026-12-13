# ward

An effect with two channels that listen to what you play. **Glitch** grabs a fragment of each note and repeats it, stutters it and turns it around. **Freeze** holds a grain of the sound as a drone under it. An envelope follower hears the notes start, so both channels follow your playing with no tempo to set. ward runs on the OP-1 Field with Open Field and OS 1.7.3, in stereo.

Made after the Chase Bliss Onward; not affiliated with Chase Bliss Audio.

## Install

1. Download the pack. [Download ward](https://github.com/ha1dcre/field-packs/raw/main/ward/ward.pack)
2. Turn on the Field and connect it over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `ward.pack`. Send the changes, confirm on the Field, and let it restart.

## Choose it

ward stands in the effect list after the stock effects. On a synth or drum sound, hold `Shift` and press `T3` to open the list, turn to **WARD** and press `T3` again for its page. It takes the delay's place in the sound (it rides the delay, the stock effect closest to it: both keep a buffer of what you played and play it back).

![ward's page: a crystal ball with copies of a repeating note circling inside](images/page.png)

On the effect screen, press **Shift + Help** to open or close the guide. Turn **Blue** to change pages. **Help** opens the Field’s own help.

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

The corners show the four values; hold `Shift` to see the shift values. In the middle is a crystal ball on a small stand, and everything in it follows the sound.

- **A note starts.** Dots fly into the glass and the note is caught in the middle: the core glows red while the glitch records its fragment, the rim turns red from the top as far as the recording has come, and sparkles twinkle round the ball.
- **The glitch.** Each repeat adds a copy of the note round the middle, like a kaleidoscope: one copy for each repeat (the last eight), in the knobs' four colours, every other one mirrored. A copy is shaped from the fragment's own peaks and is as long as Size and the part that repeats: a timing error makes it shorter and bent, a backwards repeat turns its shape round, half speed makes it longer and double speed shorter. The copies fade with the repeats, the older the fainter, and the ring turns one place with every repeat as it plays.
- **Errors.** A timing or vector error cracks the glass for a moment; a weaker repeat (condition) makes it flicker.
- **The freeze.** The ball frosts over with the drone's level, as far as Blend lets the drone sound: frost creeps up the rim, snowflakes grow, the glass turns icy and hums, glowing and dimming as the grain plays round, the rim whitens and a halo lights over the ball. As the frost takes over from the repeats, the copies slow down and stand still in the ice.
- **The stand.** Its five lamps show the level of what you play, the one in a blue ring the Sense threshold; they flash white when a note start is heard.
- **Bottom: the modes.** The error type, the fade (or HELD while you grab) and the animate mode; OFF when the effect is switched off. With animate the copies sway.

![Blend turned toward the freeze: the ball frosted over, the copies still in the ice](images/freeze.png)

![The page with shift held: sense, octave, texture and blend](images/shift.png)

![Grabbed: the repeat and the grain hold](images/grab.png)

## Status

The v2 fixes were checked on the OP-1 Field and in the emulator. Host tests cover save retries and compare the audio output with v1.

## Credits

Page and input handling adapted from [genloss](https://github.com/Rphljng/op1-field-packs) by rphljng (MIT); its licence is in [LICENSE-genloss.txt](LICENSE-genloss.txt). The sound engine is ward's own, written from public descriptions of the Onward only.

ward is distributed as a compiled pack. Install Open Field separately. [Open Field project](https://github.com/LaP0573/open-field)

The five lights track the input and hold short peaks long enough to compare with the threshold ring.
