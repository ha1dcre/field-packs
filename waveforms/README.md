# Tape Waveforms

See the audio in your Tape clips, including recordings you made before installing the pack. Tape Waveforms runs on the OP-1 Field with Open Field and OS 1.7.3. It works with the standard four-track layout and the optional 8 Tracks pack.

## Install

1. Download the pack. [Download Tape Waveforms](https://github.com/ha1dcre/field-packs/raw/main/waveforms/waveforms.pack)
2. Turn on the Field and connect it over USB. Open the installer in Chrome and choose **Connect**. [Open Field installer](https://lap0573.github.io/open-field/)
3. Under **Packs**, use **+** to add `waveforms.pack`. Send the changes, confirm on the Field, and let it restart.

## Memory on Tape

Version 6 keeps the overview and a small cache in memory. On base 82 or newer, it requests extra cache space while Tape is open and releases it a few seconds after you leave. Compared with v5, this saves about 100 KB outside Tape and uses about 34 KB more while the extra cache is active.

## Read the waveform

Press `Tape` and select a track. The selected lane expands to show both channels of the audio inside its visible clips. The clip under the playhead turns red. Neighboring clips use blue, ochre, and gray. Light-gray ticks mark clip boundaries, including cuts where the clips touch.

![Red active clip next to blue and ochre clips in Tape](images/active-clip.png)

Waveforms keeps the whole tape's waveform for every track and saves it with the reel. A tape you have already seen or played shows its waveform as soon as you open `Tape`, with nothing to load. Playing the tape fills in any part that is still missing. When Tape is stopped, Waveforms reads the visible clips first and then the rest of the selected track in the background. Until a part is measured, a thin line runs through the middle of the clip. If Tape rewrites the audio under a waveform, only those blocks are read again, and the old waveform stays on screen until then.

## Cut and record

Use the usual `Scissors`, `Lift`, and `Drop` keys. Cuts update the seams immediately. Lifts and drops re-read only the blocks they touch. While you record or overdub, the rest of the track keeps its waveform. The take is drawn in red behind the playhead for its whole length, straight from the recorder’s memory. When you press `Stop`, the take stays as drawn and nothing is read again.

![Live red waveform during an overdub](images/live-recording.png)

## Views

On the main Tape screen, click the leftmost dark-blue encoder to step to the next view. A short label in the top-right corner names the view.

- **Normal**: the selected lane is 17 pixels tall. Other tracks stay narrow strips.
- **Tall**: the selected lane is 29 pixels tall. Other tracks shrink to thin strips.
- **All Small**: Tape's own layout, with a waveform in every track's lane.
- **Focus**: every track shows its waveform, and the selected lane is 17 pixels tall.
- **Big**: the reels are hidden. The ruler sits under the timecode, with a large waveform lane for each track.

With HEADS enabled, its labelled controls sit beside the reels in Normal, Tall, All Small and Focus, and below the lanes in Big. Hold `shift` for the alternate controls or open Grain to see its four settings.

The views work with four tracks and with 8 Tracks. The view is saved between restarts and is also available under **Settings → Packs → Waveforms → Edit height** (normal, tall, small, focus, big). A Normal or Tall setting from an earlier version carries over.

![Normal view: the selected lane with colored clips and cut markers](images/view-normal.png)

![Tall view](images/view-tall.png)

![All Small view: a waveform in every lane](images/view-all-small.png)

![Focus view](images/view-focus.png)

![Big view in Free Run with HEADS values below all eight Waveforms lanes](images/view-big.png)

## Compatibility

Tape Automation v11 or newer draws its notches over the waveform in Normal and Tall with Open Field Base 61 or newer. Every view that moves the lanes tells Open Field where they are, and Big also tells it where the ruler went, so packs that read those positions draw on the moved lanes. Tape Automation itself was not checked with the three new views. The compatibility fix was tested on an OP-1 Field and checked in the emulator on Base 63 with four and eight tracks.

Emulator checks also covered live recording, cuts, lifts, drops, overdubs, and reopening an existing clip. Version 4 was checked in the emulator with four tracks and with 8 Tracks. The checks covered a 13-second take after an existing clip, an overdub inside a clip, a take on track 5, a restart that showed the saved waveform immediately, and the first opening of a tape with no saved waveform. Every view was also checked stopped and while recording, the saved view after a restart, and an earlier Tall setting carried over.

Tape Waveforms is distributed as a compiled pack. Install Open Field separately. [Open Field project](https://github.com/LaP0573/open-field)

## Big view during playback

At overview zoom, background lanes group two display pixels per peak while Tape plays. Stop for full detail, or select any track to see its waveform at full detail immediately. The selected and recording lanes keep their detail.
