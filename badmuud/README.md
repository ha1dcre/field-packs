# bad muud

A dark, grumpy spatial effect and an always-listening micro-looper for Open Field on the OP-1 Field (OS 1.7.3). Soup, Relay and Flip shape the wet channel. Mask, Radio and Burst rearrange the loop. Glue drives the two channels together, and Clock slows them both in steps. Everything sounds a little broken, like worn tape and a cheap radio. Glue and Modify set how broken.

made after the Chase Bliss Bad Mood; not affiliated with Chase Bliss Audio

## Install and open

1. Download the pack. [Download bad muud](https://github.com/ha1dcre/field-packs/raw/main/badmuud/badmuud.pack)
2. Turn on the OP-1 Field and connect it over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `badmuud.pack`. Send the changes, confirm on the Field and let it restart.
4. Hold **Shift** and press **T3** on a synth or drum sound, turn to **BAD MUUD**, then press **T3** again. The pack is also in the mixer's master effect list.

bad muud rides **delay**, the stock delay effect. It can sit on the master with muud on a sound, or the other way round. Each instrument and the master have their own effect slot. A sound saved with bad muud keeps delay as its switched-off fallback and plays dry on a Field without the pack.

![bad muud with Radio and Soup](images/page.png)

The four corners read like muud's, ward's and lozzy's: a heading in the knob's colour over a large thin value, with the modes in one line under the picture. In the middle a grumpy old radio plays along. Every note squashes it and kicks its aerial, which also wobbles with the input level. The speaker grille opens with the wet sound and spits static. Soup blows smoke rings, Relay drops a ball that bounces once per repeat, and Flip throws sparks up and down, wider for a wider pitch pair. Catch a loop and the radio puffs up and flashes red. Overdub keeps it red and scowling. Switch the effect off and it falls asleep.

On the effect screen, press **Shift + Help** to open or close the guide. Turn **Blue** to change pages. **Help** opens the Field’s own help.

## Gain Settings

On the effect screen, press **Shift + Help**. Turn **Red** left for **Classic** or right for **Balanced**. The underlined mode applies immediately and is saved with the sound or master. Press **Shift + Help** again to return. Turn **Blue** to browse the rest of the guide.

Classic is the default and preserves the original levels. Balanced shares the output level between the live signal and the loop, which smooths catches and releases. Balanced also trims the level after Glue saturation. Bad Muud keeps some live signal in the effect mix.

![Gain Settings with Balanced selected](images/gain.png)

## Controls

| Knob | Turn | Shift + turn | Click | Shift + click |
|---|---|---|---|---|
| Blue | **Time** · Soup decay, 15 ms to 1 s of Relay, or 25 to 330 ms Flip grains | **Clock** · ¼, ⅓, ½, ⅔, ¾ or full speed | Catch or release | |
| Ochre | **Modify** · Soup damping and crush, Relay feedback, or Flip pitch pair, and the depth of the wow | **Loop Modify** · Mask depth, Radio station, or Burst repeats | Next wet mode | Previous wet mode |
| Grey | **Length** · 100 ms to 3 s at full Clock | **Blend** · wet channel to loop, both up at the middle in Classic and equally blended in Balanced | Next loop mode | Previous loop mode |
| Red | **Mix** · dry to effect | **Tone** · dark to open | Next route | Glue Off → Warm → Hot → Ruin |

Press blue to catch what just played. A short press releases a playing loop with a fade. Hold blue on a playing loop to overdub. The red-knob route selects **IN** for parallel processing, **LOOP>WET** to send the loop into the spatial channel, or **WET>LOOP** to record the spatial channel into the loop. Clock also changes the effective delay and loop lengths. The lower the Clock, the more its rate wanders, so slow settings sound worn and unsteady. A little live signal remains in the wet mix to carry notes while the delay fills or a mode changes.

**Glue** is a saturator at the end of both channels. It squashes the upper half of the wave harder than the lower half, which adds grit. Off and Warm keep the damage mild. At Hot and Ruin the saturator's bias starves now and then, so quiet tails sputter as they fade. Ruin crackles when you hit it hard. Each Glue step also deepens the wow, darkens the tails and makes the radio less steady.

![Shift controls and the Radio station dial](images/shift.png)

## Wet channel

- **Soup** · A dark half-rate reverb with a coarse input hold, fed through a short wobbling tape pre-delay. Turn up Modify for more damping and a rougher texture. The tail ducks gently with incoming notes. Loud playing makes the pitch sag a little.
- **Relay** · A tape-gliding delay with dark feedback and long repeats that lose detail on each pass. The tape head wows and flutters, and the pitch sags under loud notes, so later repeats wander further.
- **Flip** · Two windowed pitch heads with a different voice on each side. Modify selects pairs of forward and backward intervals. Each grain lands slightly off pitch.

See the wet modes while the same station plays. [Relay screenshot](images/relay.png) · [Flip screenshot](images/flip.png)

## Looper and Radio

- **Mask** · A full-speed loop gated hard by the playing. Move Loop Modify up to drop the loop further (down to about −18 dB at Ruin, never silent) while you play.
- **Burst** · Two overlapping grains repeat a short fragment before skipping ahead. Loop Modify sets about how many grains repeat. Each burst holds a little more or less and skips a ragged distance, and with Glue some skips go backward.
- **Radio** · Hold **Shift** and turn ochre to tune in a station. The needle on the radio's dial jumps to the station, and its name stands under the radio. Glue heats the radio from warm orange to a red-hot glow that shakes on loud notes.

Every station sounds like an AM radio: a narrow band, a mains hum and static that follow the loop's level. Changing station swings the loop off tune before it settles. Static bursts in now and then. Sometimes the station fades under its static for a moment and comes back. It never fades to silence. Glue makes all of this happen more often.

| Station | Sound |
|---|---|
| Tape | A dark tape head that warbles and now and then drags slower for a moment |
| Ambient | Overlapping grains scan the loop at quarter speed |
| Orchestral | A lower register with slow swells |
| Shoegaze | A reverse wash pushed into fuzz |
| Dance | Alternating half, normal and double speeds through a thinner filter |

## Status and credits

The v2 fixes were checked on the OP-1 Field and in the emulator. Host tests cover save retries and compare the audio output with v1.

The pack builds on muud and includes code adapted from genloss by rphljng under the MIT license. [MIT license](LICENSE-genloss.txt)

The Classic and Balanced builds were checked on the OP-1 Field.
