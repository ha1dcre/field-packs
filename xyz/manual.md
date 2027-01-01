# XYZ

An eight-track pattern sequencer. Eight scenes link patterns across eight tracks. Each track has eight patterns with their own length and clock division, up to 64 steps per pattern, and can keep a captured sound from the Field's browser. Every word on XYZ's screens is set in the OP-1 Field's own letters.

![Steps with a recorded chord held for 15.75 steps](images/step-holds.png)

## Before updating to v35

Use Open Field 0.54 (base 82) or newer for captured sounds, WAVs, track delay and the Slice, Reverse and Pitch pads on Perform.

**Back up your tapes and XYZ data before updating.** XYZ v35 uses the same project format as v33 and v34. XYZ v32 cannot open projects saved in this format. Keep a copy of the original if you might switch back.

## Open XYZ

`synth` or `drum`, then `shift` + `sequencer`

1. Press `synth` or `drum`.
2. Hold `shift` and press `sequencer`.
3. Choose **XYZ** with `blue` and confirm with `sequencer`. The Field keeps the choice separately for Synth and Drum.

The four pages sit on the tabs at the top: `T1` Steps, `T2` Sound, `T3` Scenes, `T4` Mix. Under them, an orange line appears only when something needs attention: **DSP OFF**, **TAPE OFF**, **SAVE ERROR**, **REC**, **SOLO** with the track, **ARMED**, a queued scene such as **SCENE > 3**, or **TEMP SAVE**.

## Choose the interface

From **Steps** or **Pattern View**, press `shift` + `help`. Turn `blue` to **Design**, then turn `ochre` to switch layouts. Click `orange` to return.

![Design tab with previews of Classic, Play and Focus](images/design.png)

You can also use Settings. Press `shift` + `com`, then `T1`. Under **Packs**, select **XYZ** and press `ochre`. Turn `orange` to choose **Classic**, **Play** or **Focus** under **Interface**. The Field remembers your choice across projects.

**Classic** is the default. It shows numbered steps and more shortcuts at once. XYZ keeps your saved choice of Classic, Play or Focus.

The first time you open Play on Steps with playback stopped, a five-second guide shows the three interfaces and the Design shortcut. You can start playing or editing immediately. Press **Help** for instructions on the current page.

In Play, look below the page icons for shortcuts. Press T1 on Steps for the piano roll, T2 on Sound for details or T3 on Scenes for Pattern View. Hold Shift to see more controls. Turn a knob on these pages or in Mix and a matching coloured dot marks a brief explanation. Recording and warning messages take priority.

**Play** uses page icons and bouncing balls. Larger balls mean louder hits. Press T1 on Steps for a one-octave piano roll. Each dot marks the start of a note and its tail shows the length. Scenes follows the keyboard layout. Mix has vertical meters with a white line for each level setting.

**Focus** uses page names, slim velocity bars and a two-column mixer. In Scenes, the eight bars below each scene number show the pattern chosen for each track. Taller bars mean higher pattern numbers. Muted tracks are dim. Press T1 on Steps to see two octaves across 16 steps. The left edge marks each C. A pitch keeps its colour across octaves.

![Focus piano roll with two octaves and coloured notes](images/focus-roll.png)

In both layouts the white frame marks the edit cursor and the yellow line follows playback. Hold Shift in the piano roll for step settings. Large text uses a shared eight-step layout. Hold Help to switch back to regular text.

## Help and big text

| Key | What it does |
| --- | --- |
| tap `help` | The manual for the page you are on. Tap again to go back. |
| hold `help` | Big text, everywhere in XYZ. Hold again for the standard size. |

In big text, **Steps**, **Piano Roll** and **Pattern View** show eight steps at a time. Pattern View still shows all eight tracks, and the pattern keeps its full length.

![The Steps page in big text](images/steps-large.png)

## Make a pattern

`T1`

1. Pick a track with the sound-slot keys `1`–`8`.
2. In **Preview**, play notes and chords to try them. Click `grey` (it reads **SET NOTE**) to put the last note or chord on the selected step, without recording.
3. Press `rec` to write notes as you play. Stopped, releasing the last key saves the step and moves on. Playing, **Live Rec** writes to the running step. `shift` + keyboard adds notes to the step. `rec` again or `stop` goes back to Preview.
4. `←` `→` move one step. Hold `shift` and press a top-row key to jump within the bank: `synth` to `mixer` are steps 1–4, `T1`–`T4` steps 5–8, `1`–`8` steps 9–16.
5. Press `play`. Hold a track's `1`–`8` and press `play` to hear that track alone.

- `blue` turn for the step; click for **NEXT PAGE** when the pattern is longer than one screen
- `ochre` turn for the pattern's length; click for the next track
- `grey` turn for velocity; click for **STEP ON**, **STEP OFF** or **SET NOTE**
- `orange` turn to hold a note or chord across steps; click to audition the step

Tap `scissors` to clear a step, hold and release it to clear the pattern. `drop` undoes.

The line under the steps shows the held duration. **Hold** gives the length of the longest note in the selected step. **15.75** means 15 steps and three quarters. The line can continue onto another bank or around the loop.

Hold `shift` and turn `blue` for **Rate**. **1/4** advances once a beat and **1/2** every two beats. The rate is saved with the track's pattern.

## Piano roll

`T1` on Steps

The outlined cell is a pitch at a step. Notes stacked in a column make a chord; a bar to the right is a held note. `T1` goes back to Steps.

![The piano roll, a held note and its length in quarter steps](images/piano-roll.png)

| Control | What it does |
| --- | --- |
| turn `blue` or `←` `→` | Moves the cursor in time. |
| turn `ochre` | Moves the cursor in pitch. |
| click `grey` | Adds or removes the note at the cursor. |
| turn `grey` | The note's velocity. |
| turn `orange` | The note's length in quarter steps: 8 for two steps, 16 for four. |
| click `orange` | Auditions the step. |

Each pitch of a chord keeps its own velocity and length. `shift` + turn `blue` sets the track's grid division.

## Record, Bars, Rhythm and Design

`shift` + `help` on Steps or Pattern View, then turn `blue` for the tool

- **Record**. Turn `ochre` for **Grid**, **50%** snap or **Played** timing. From stopped, click `orange` for a four-beat count-in and play. `stop` ends it. A step holds up to five pitches. Click `grey` to hear steps while scrubbing.
- **Click**. In the Record tool, turn `orange` to choose **Whole Take** (default) or **Count In Only**. The first beat of each bar sounds higher. A note played in the last half beat of the count-in lands on step 1 and sounds on the downbeat. The click stays silent while Tape runs.
- **Bars**. Turn `ochre` for a bar. Click `grey` to put a copy right after it, turn `grey` to transpose, or use `←` `→` to swap whole bars. Click `orange` to go back.
- **Rhythm**. Click `ochre` in Pattern View to open it directly. Turn `ochre` for hits and `grey` to rotate. Keys `1`–`8` toggle steps and the arrows switch banks. Click `orange` to keep it, or `blue` to cancel.
- **Design**. Turn `ochre` to choose Classic, Play or Focus. Click `orange` to return.

## Random steps

`shift` + click `grey` on Steps

A new rhythm for the selected track. Melodic sounds get single notes from the root and scale; drum kits use different pads, Drum Sampler kits too. `drop` undoes it.

## Sound

`T2`

![Synth capture with the destination track and note counter](images/capture-progress.png)

- `blue` click for the Synth browser
- `ochre` click to audition the sound
- Press `T2` again or click `grey` to open or close **Details** for built-in sounds, WAV slots and the captured patch
- `orange` click for the Drum browser

In the Field's browser, `blue` picks the category and `ochre` the preset. Play to hear it, then press `sequencer` to give it to the XYZ track. Sampler presets come in as they are; drum kits keep their pad settings. A native synth is captured at six pitches, about two seconds each. The progress screen shows the track, the current note or drum pad, and when XYZ is saving.

Hold `shift` for the key and scale: `blue` the root, `ochre` the scale, `grey` **NOTE**, **TRIAD** or **SEVENTH**.

Your own WAVs go in **XYZ Samples** as `sample1.wav` to `sample8.wav`. Use 16-bit PCM at 44.1 kHz, up to two seconds each.

## When opening a project

On Steps, **WAIT RAM** means XYZ is waiting for memory. **LOAD** means it is loading saved sounds. **READY** appears briefly when the captures are available. For a complete first pass, wait for **READY** before pressing `play` if you see either loading message.

## WAV slices

`T2`, then `shift` + click `orange`

Turn `blue` to pick a WAV slot. Click `orange` for **Slice**. The waveform shows 16 equal divisions. Play the first 16 chromatic keys to trigger slices and use Steps or Piano Roll to record them. Click `orange` again for one-shot playback. One track can use Slice at a time.

![A WAV split into 16 slices in Sound Details](images/wav-slices.png)

## Live or captured patch

`T2`, click `grey`, then click `ochre`

On a track with captured audio, `ochre` switches between **Use Live** and **Use Capture** for the selected pattern. Live follows the Field's active Synth or Drum patch with its own synthesis. With Open Field base 0.41 or newer, up to two other native sounds play live too; a third stays silent.

**Capture level in v35.** Recorded synth and drum patches now play back louder, including captures from earlier versions. Start with the volume low if you raised a track to compensate. Check **T4 Mix** and use the blue knob to rebalance it. You can compare the same pattern with **Use Live** and **Use Capture** in Sound Details. The level still depends on the patch, velocity and mix. Imported sampler presets and WAVs keep their existing gain.

## Step locks and commands

`shift` + a top-row key: Step Locks

Click `blue` for **Step Automation**: sample start, pitch, low-pass cutoff and FX wet. Hold `shift` for timing and conditions. Hold `shift` + the step and press `←` `→` to nudge it.

`shift` + click `orange` on Steps: Step Commands

![Step Commands: Stutter on a step, chosen with the top row](images/commands.png)

- `blue` turn for the command; click to go back
- `ochre` its chance
- `grey` turn for Stutter's repeats; click to clear the command
- `orange` the Live Punch that `shift` + `scissors` plays

**Reverse** flips the playing direction each time. **Forward** sets it forward again. **Stutter** repeats the step. `shift` + `play` plays the Fill steps while `play` is held.

## Perform

`T4`, then click `blue` (**PERFORM**)

The keys `1`–`8` choose the instrument; the keyboard still plays it. Hold a pad `T1`–`T4` to play it. Turn `orange` to change the setting shown on screen. Click `ochre` to switch between bank A and bank B.

![Perform, bank A on track 2](images/perform-a.png)

| Bank A pad | What you hear | Orange |
| --- | --- | --- |
| `T1` Roll | Repeats the programmed hit or chord. Rests stay silent. | 2, 3, 4 or 8 hits a step |
| `T2` Reverse | The recent audio backwards while the pattern runs on. | 1/8, 1/16, 1/32 note, then Step Order |
| `T3` Stutter | Repeats the last step played, over rests too. | 2, 4, 8 or 16 hits a step |
| `T4` Slice | Loops the instrument's recent audio, its effect included. | 1/16 to 1/128 note |

| Bank B pad | What it does | Orange |
| --- | --- | --- |
| `T1` Pitch | Shifts the playing sound, held notes too. | −12, −7, +7, +12 semitones |
| `T2` Crush | Lowers the bit depth. | 12, 8, 6, 4 bits |
| `T3` Saturate | Soft-clipping drive. | +3, +6, +12, +18 dB |
| `T4` Filter | A low-pass filter. | 6 kHz to 250 Hz |

## All tracks

Press the selected instrument's key `1`–`8` again in Perform

The header reads **ALL** and the pads play on every track at once. **Roll** and **Stutter** repeat each track's own steps. **Reverse**, **Slice** and bank B work on the summed output, as one effect on the whole mix. Latch, fills and Vary work as on one track; FX REC is off. Press the key again, or another track's key, to go back to one track.

## Latch, fills and vary

| In Perform | What it does |
| --- | --- |
| click `orange` | **Latch**: the pad keeps playing after you let go. Tap it again to stop. |
| `shift` + `T1`–`T4` | **Fill on the bar**: the pad plays from the end of the bar up to the next downbeat. The same pad again cancels it. |
| `shift` + click `orange` | **Fill Mode** queues a fill with one pad press. |
| turn `blue` | The fill's length: 1/8, 1/4 or 1/2 note. |
| turn `grey` | **Vary**, off or 1–7: hits may swap with others from the same place in the beat, now and then as a two-hit roll. |
| turn `ochre` | **Vary seed**, 1–16: the same seed gives the same variation. |

**Keep it.** Click `grey` to arm **FX REC** and play the pads while the pattern runs: the effect and its amount go into the track's pattern at quarter-step resolution. `drop` undoes the pass, `shift` + `drop` redoes it, `shift` + `scissors` clears the lane.

**On Tape.** With Tape chords on (`shift` + `help` in Tape), click `orange` beside **FX** for the pads. `shift` + `T1`–`T4` queues a fill, shown as **CUE**. `blue` gives `T1`–`T4` back to the Tape tracks.

## Scenes

`T3`

![Scenes: the first eight piano keys launch scenes](images/scenes.png)

The first eight chromatic keys launch scenes 1–8, at the next bar while playing. Hold `shift` and press a key to pick a scene to edit.

- `blue` turn for the track's pattern; click for **Sequences**
- `ochre` the scene you edit
- `grey` turn for the next scene; click for the scene's own mutes and wet levels (**MIX**)
- `orange` turn for the bars before the change; click to launch

`shift` + `lift`, then a piano key, copies the scene there. `lift` again cancels.

## Pattern view

`T3` on Scenes

![Pattern View: all eight tracks, each with its own length](images/pattern-view.png)

- `blue` click for the next bank of steps
- `ochre` turn for the track's pattern length, click for Rhythm
- `grey` turn to move the cursor; click for **ON/OFF**
- `orange` click for Step Commands in the grid

`1`–`8` pick the track. `rec` enters notes in the grid. `T1` opens Steps at the cursor; `T3` goes back to Scenes.

## Save and checkpoints

XYZ saves each tape's bank after a short pause. `shift` + `rec` saves at once. On Scenes, `shift` + click `ochre` makes a temporary checkpoint and `shift` + click `orange` goes back to it; `shift` + `rec` keeps the changes.

## Sequences

Click `blue` on Scenes

![Sequences: four slots for this tape, four shared](images/library.png)

| Keys | Slots | For |
| --- | --- | --- |
| `1`–`4` | This Tape | Four arrangements of this tape project. |
| `5`–`8` | Shared | Four arrangements for any tape on this Field. |

Choose a slot with its key. Click `grey` to save, again to overwrite. To load, stop, then click `ochre` twice. `orange` goes back. Loading keeps the tape's audio, cue and routing. Shared slots are the files `sequence-01.xyz` to `sequence-04.xyz` in **XYZ Sequences**.

## Mix

`T4`

![The mixer with track 2 soloed](images/mix.png)

- `blue` turn for level; click for **Perform**
- `ochre` turn for pan; click to solo the track
- `grey` turn for the tempo; click for **Record to Tape**
- `orange` turn for swing; click for Track FX, where `blue` picks the effect and `ochre` its wet level

`shift` + `1`–`8` mutes a track. Each strip's meter turns orange where the output clips. To duck a track, hold `shift`: turn `blue` for the track that pushes it down and `ochre` for the depth, 1–7.

## Groove per track

On `T4` Mix, select a track and click `orange` for Track FX. Hold `shift` while turning a knob.

- `grey` sets **Swing** from 0 to 12. Turn fully left to **Song** to follow the swing on Mix.
- `orange` sets **Feel**. **Push** plays early, **Lazy** plays late and **On Beat** removes the offset. Step timing and feel together stay within four ticks either way.

Try **Lazy 2** on a snare and leave the kick **On Beat**. The project saves both settings.

## Record to Tape

`rec` on Mix, or click `grey`

![Record to Tape: eight passes, one track at a time](images/tape-route.png)

| Mode | What goes to Tape |
| --- | --- |
| Selected | The whole XYZ mix, to the selected Tape track. |
| Groups | The XYZ tracks you send to the selected Tape track: `1`–`8` pick one, `grey` sets its destination. |
| Separate | Eight passes: XYZ tracks 1–8 to Tape tracks 1–8. Each pass overwrites its range. |

Turn `blue` for the mode and `ochre` for **Free** or 1 to 256 bars. Click `ochre` to keep the stopped playhead as the cue, `orange` to go back to it.

For **Separate**, install Open Field's **8 tracks** pack and turn Tape's loop off. Stay on this page, hold `rec` and press `play`. In **Free**, `stop` ends the first pass and sets the length of the other seven; `stop` again cancels.

## Chords on Tape

`shift` + `help` in Tape

1. The header shows the XYZ track the keyboard plays, for example **CH7**.
2. `shift` + `1`–`8` picks the XYZ instrument; the Tape track keys still pick where Tape records.
3. Press `play`. On pitched tracks the white keys play scale chords and the black keys single notes; drum tracks play their pads.
4. To print the arrangement with your playing, choose **Selected** in Record to Tape, hold `rec` in Tape and press `play`.
5. `shift` + `help` again for the regular Tape keyboard.

## If something is wrong

- **No sound**: check the track in Mix and audition it on Sound. **DSP OFF** means the pack did not load or the Open Field base is too old.
- **Working memory**. XYZ requests memory for Perform, captures, WAVs and delay when needed. It releases it after ten seconds with the page closed, the sequencer off and no Tape batch running.
- **FX DRY** on a track: XYZ bypasses its effect for a while under high load. Mix shows the DSP load and voices.
- With base 85 or newer, Track FX can run two effects when enough processing time is available. Mix shows the load of XYZ itself. Check **PERFS** for each effect.
- **CPU OFF** on Track FX: Open Field switched the effect off for its load. Click `ochre` to bring it back.
- **LIMIT**, **LOADING** or **NO ROOM** on Track FX: no sound time free for the effect, its memory is being prepared, or no memory is left. Choose a lighter effect, or lower another track's effect to 0 wet.
- **Back up a project**: the tape, and its XYZ data under `user/pf/patterntracks/`. Add **XYZ Sequences** and **XYZ Samples** for shared slots and your WAVs.
