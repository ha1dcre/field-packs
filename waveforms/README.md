# Tape Waveforms

See the audio in your Tape clips, including recordings you made before installing the pack. Tape Waveforms runs on the OP-1 Field with Open Field and OS 1.7.3. It works with the standard four-track layout and the optional 8 Tracks pack.

## Install

1. Download the pack. [Download Tape Waveforms](https://github.com/ha1dcre/field-packs/raw/main/waveforms/waveforms.pack)
2. Turn on the Field and connect it over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `waveforms.pack`. Send the changes, confirm on the Field, and let it restart.

## Read the waveform

Press `Tape` and select a track. The selected lane expands to show both channels of the audio inside its visible clips. The clip under the playhead turns red. Neighboring clips use blue, ochre, and gray. Light-gray ticks mark clip boundaries, including cuts where the clips touch.

![Red active clip next to blue and ochre clips in Tape](images/active-clip.png)

Waveforms keeps the whole tape's waveform for every track and saves it with the reel. A tape you have already seen or played shows its waveform as soon as you open `Tape`, with nothing to load. Playing the tape fills in any part that is still missing. When Tape is stopped, Waveforms reads the visible clips first and then the rest of the selected track in the background. Until a part is measured, a thin line runs through the middle of the clip. If Tape rewrites the audio under a waveform, only those blocks are read again, and the old waveform stays on screen until then.

## Cut and record

Use the usual `Scissors`, `Lift`, and `Drop` keys. Cuts update the seams immediately. Lifts and drops re-read only the blocks they touch. While you record or overdub, the rest of the track keeps its waveform. The take is drawn in red behind the playhead for its whole length, straight from the recorder’s memory. When you press `Stop`, the take stays as drawn and nothing is read again.

![Live red waveform during an overdub](images/live-recording.png)

## Taller edit lane

On the main Tape screen, click the leftmost dark-blue encoder to switch the selected lane between **Normal** (17 pixels) and **Tall** (29 pixels). The height follows the selected track. Other tracks remain visible as narrow strips. The setting is saved between restarts and is also available under **Settings → Packs → Waveforms → Edit height**.

![The selected Tape lane in Tall mode with colored clips and cut markers](images/tall-edit-lane.png)

## Compatibility

Tape Automation v11 or newer draws its notches over the waveform in both Normal and Tall with Open Field Base 61 or newer. The compatibility fix was tested on an OP-1 Field and checked in the emulator on Base 63 with four and eight tracks.

Emulator checks also covered live recording, cuts, lifts, drops, overdubs, the height shortcut, and reopening an existing clip. Version 4 was checked in the emulator with 8 Tracks. The checks covered a 13-second take after an existing clip, an overdub inside a clip, a take on track 5, a restart that showed the saved waveform immediately, and the first opening of a tape with no saved waveform.

Tape Waveforms is distributed as a compiled pack. Install Open Field separately. [Open Field project](https://github.com/LaP0573/open-field)
