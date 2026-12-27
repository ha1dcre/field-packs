# HEADS

Give each track in Tape its own playhead. Run the heads together with separate speeds, directions and loops. HEADS reads the tape's existing clips and keeps the head settings per tape.

## Turn HEADS on

`shift` + `ochre`

On Tape, hold `shift` and click `ochre`. Use the same gesture to switch HEADS off. To open the five-page guide on the Field, press `help` while HEADS is on. Turn `blue` to change pages.

HEADS uses all four stock tracks, and all eight with 8 Tracks v21. Press `T1` through `T4` to select a track. Hold `tape` with those keys to select tracks 5 through 8.

## Play the tape

| Action | Key |
|---|---|
| Start Free Run with the tape stopped | `play` |
| Start stock playback and send stock transport sync | `shift` + `stop` |
| Restart all heads together | `shift` + `help` |
| Restart all heads during Free Run | `play` |
| End Free Run | `stop` |

Free Run plays every track with clips while the stock Tape position stays still. With no active loop, a head parked in a gap starts at the next clip in its playback direction. Outside the track's recorded range, it starts at the first clip, or the end of the last clip in reverse. The selected track's faint marks show its recorded range when it has no loop points. Armed or held `rec` makes `play` start stock recording.

![Free Run in the Tape view](images/free-run.png)

## Set a head

- `blue`: speed. Turn through musical ratios from one quarter to four times speed, or hold `shift` for fine steps.
- `ochre`: pitch from -12 to +12 semitones. Hold `shift` and turn to set the chance of a jump on each sixteenth.
- `grey`: forward, reverse or ping-pong. Hold `shift` and turn for head volume.
- `red`: offset in sixteenths. Hold `shift` and turn for 1 ms steps.

Click `ochre` twice quickly to roll the selected head's settings. Hold `shift` and click `blue` to switch that head off or on. Hold `shift` and click `red` to reset the head.

The four colour-coded values are labelled next to the reels in Normal, Tall, All Small and Focus. In **Big**, they sit below the tracks. Hold `shift` to show fine Speed, Jump, Volume and fine Offset. Release it to return to the normal controls.

## Loop one track

1. With HEADS on, select a Tape track. Use the Tape arrows to place the cursor at the start of the range and press Tape trick **1 (IN)**.
2. Move the cursor to the end of the range and press Tape trick **2 (OUT)**. Each key captures the playhead position at the moment you press it. In stock playback it uses the Tape cursor. In Free Run it uses the selected track’s moving head. The first valid range turns the loop on and shows two marks.
3. Press **Play** to hear it in Free Run. Tape trick **3 (loop)** toggles the loop and keeps both points.

Moving either point keeps the current on/off setting. If you set Out earlier on the tape than In, the two positions swap. If an edit removes all audio inside the loop, its old points clear. You can set a fresh range after recording again.

To set the original Tape loop while HEADS is on, hold **Shift** when pressing **1 (IN)** or **2 (OUT)**. **Shift + 3 (loop)** toggles the Tape loop. The selected head keeps its own loop points and setting.

![The selected track with its own loop](images/loop.png)

## Use grains

`shift` + `grey`

Hold `shift` and click `grey` to open or close the GRAIN page for the selected head.

- `blue`: grain size from 20 to 500 ms.
- `ochre`: grain pitch from -12 to +12 semitones.
- `grey`: scatter from 0 to 1 s.
- `red`: mix from dry head at 0% to grains at 100%.

![Grain controls on Tape](images/grain-page.png)

## Compatibility

Needs OS 1.7.3 and Open Field 0.54 (base 82) or newer. HEADS requests about 3.24 MB for four tracks or 6.40 MB for eight tracks when switched on. It shows **no room** if the memory is unavailable. Switch HEADS off to release the memory. HEADS works with Tape Waveforms. Eight active grain heads in Big can slow the display.

If you installed `head.pack`, replace it with `heads.pack`. Both use the same saved tape settings. HEADS starts off after a restart or tape change.

[Read the full HEADS guide](https://github.com/ha1dcre/field-packs/blob/main/heads/README.md)

The selected head has a cap on the Tape display. Bright brackets mark the active loop edges.
