# bluup

[Download BLUUP](https://github.com/ha1dcre/field-packs/raw/main/bluup/bluup.pack)

bluup is a stereo overdub looper for the OP-1 Field. It follows the Field’s tempo, keeps four undo steps and lets you print Motion, Texture and Stability into the loop. The library stores four loops with their editable history.

## Install and make a loop

1. In [Open Field](https://lap0573.github.io/open-field/), add `bluup.pack` as a local pack and send it to the Field. Requires OS 1.7.3 and Open Field with level 10 effect support.
2. Select a synth or drum sound. Open its FX picker with **Shift + T3**, choose **BLUUP**, and confirm with **T3**. The first screen defaults to a four-beat loop.
3. Click **Blue**, then play. Beat lengths close the loop automatically. With **Free**, click Blue again to close it. Click **Red** to stop or restart playback from the beginning of the loop.
4. Click **Blue** again and play over the loop. The overdub starts at the next loop boundary. Click **Grey** to undo a complete pass, or **Shift + Grey** to redo it. The five lights below the reel show your layer history. Amber marks the current layer.

A beat-length capture begins on the next beat when Tape is running. With Tape stopped, it starts immediately at the current tempo. Stopping Tape while waiting for the beat cancels the arm. Captured loops keep their length when the tempo changes. The maximum loop length is **7.5 seconds**. If the chosen beat count would exceed that, the ready screen shows the whole beats that fit.

Press **Shift + Help** on the bluup screen or in Library to open or close the guide. Turn **Blue** to browse. **Help** opens the Field’s own help.

## Shape the loop

Each corner follows the color and position of its Field knob. The small square marks the knob’s click action. The Blue click label follows the next action, from Record to Overdub or Finish. The reel shows the loop position and changes color while recording, overdubbing or printing.

| Knob | Turn | Click | Shift + turn | Shift + click |
| --- | --- | --- | --- | --- |
| Blue | Length for the next take | Record or overdub | Feedback | Toggle one-shot playback |
| Ochre | Motion | Print one pass | Stability | Cycle Normal, Additive, Sampler |
| Grey | Texture | Undo | Browse layers | Redo |
| Red | Dry/loop mix | Stop, restart or trigger sample | One Pass or Continue | Open Library |

- **Motion** supplies forward, reverse, half speed, double speed, repeat, and rotate. Half speed plays the first half of the source at half speed within the existing loop length. Double speed fits two repeats into that length.
- **Texture** supplies clean, pitch drift, low-pass softening, bit crush, rhythmic gate, and drive. You can try Motion and Texture while a loop plays. Click Ochre to make the current changes part of the audio in the next pass. After printing, turn the modifier away and back to apply it again.
- **Trim** plays the first half twice, keeping the loop on the same grid. **Scramble** jumps between eighths of the loop, with a new pattern each pass. Both smooth their cuts and can be printed.
- **Swap** quiets the old loop while you play. In Additive mode, what you play takes its place on the next layer.
- **Stability** starts at 28% for light saturation, dulling and uneven pitch. Turn it to 0% for clean playback. At higher settings the loop develops more pronounced pitch swings and brief dips. Use Print to age a single pass or use Additive overdubs to wear the old loop down while fresh playing stays clearer. Undo takes you back to the earlier recording.
- **Normal** overdubs layer new input over the saved loop. **Additive** records the active modifiers into each pass. For a loop that evolves on its own, click **Shift + Ochre** for Additive and turn **Shift + Red** to Continue. Choose Soft with Grey and start an overdub with Blue. Each pass gets darker. Click Blue during a pass to finish at the boundary. The last pass stays printed and Grey can undo it.
- **Overdub monitoring** keeps the same balance as playback. Red sets the mix between your live sound and the existing loop. At 100% Mix the normal monitor plays only the loop. Turn Red down to hear yourself play. Swap still brings your live sound forward as it ducks the loop. Your new notes are recorded at full input level and join the loop on the next pass.
- **Shift + turn Blue** sets how much of the previous pass stays in each new overdub. At 100%, all of the previous pass stays.
- **Shift + turn Red** switches between One Pass and Continue. While in Continue, click Blue again to finish after the current pass. For a single-pass dub, clicking again before it finishes cancels that pass.
- Bypassing bluup cancels an unfinished recording or print. Completed layers stay available when you turn the effect back on.

## Replace and retrigger

Hold **Shift** and click **Ochre** until the screen reads **SAMPLER**. Blue records a replacement take. With Length set to Free, click Blue again to end the capture. Click Red to trigger or restart it. Shift + Blue switches between looping and one-shot playback. A completed replacement begins its own layer history.

## Save and recall

Hold **Shift** and click **Red** to open Library. Turn Blue to choose one of four slots, click Ochre to save, or click Grey to load. Click Red to return to the reel. Confirm when replacing a saved slot or loading over a working loop. The load pauses playback and restores the stereo audio, selected layer and undo/redo history. Current modifiers still shape the recalled audio.

**Previous** is the safety copy of the loop you had before the last load. Disk operations pause playback and show their status in the Library. To clear the working loop, hold Shift and click Red in the Library, then repeat Shift + Red on the reel to confirm.

## Record to Tape

With bluup playing on your synth or drum sound, switch to **Tape**, select a destination track and position, then hold **REC** and press **PLAY**. Press **STOP** to end the recording. The sound’s mix controls what reaches Tape. Use Library to keep your editable layers across restarts.

If you select bluup as a master effect, use the Field’s **Ear** input to resample the master output. For the direct workflow above, select bluup on the instrument instead.

The screen uses the same lettering and number masks as MUUD. [Typeface license](../muud/LICENSE-genloss.txt).

## Effect display

![Twin Reels with Drive selected](images/page.png)

The left reel follows the loop. The right reel shows the chosen Motion. Crush is stepped and violet, while Drive is orange. Hold **Shift** and turn **Grey** to browse completed layers. Grey click undoes a layer. Shift + Grey click redoes it.
