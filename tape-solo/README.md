# Tape Solo

[Download Tape Solo](https://github.com/ha1dcre/field-packs/raw/main/tape-solo/tape-solo.pack)

Tape Solo keeps one Tape track soloed on the OP-1 Field. The stock Field solos a track only while you hold its key. With Tape Solo, a double tap latches the solo, so your hands are free for the knobs, the tape and the other keys.

![Track 2 soloed: a small orange s beside the track number](images/solo.png)

## Install

1. With OS 1.7.3 and Open Field base 71 or newer, connect the Field over USB and choose **Connect** in the [Open Field installer](https://lap0573.github.io/open-field/).
2. Under **Packs**, use **+** to add `tape-solo.pack`. Send the changes, confirm on the Field and let it restart.

Tape Solo has no page of its own. It works on the Tape screen.

## Solo a track

1. On the Tape screen, tap `T1`, `T2`, `T3` or `T4` twice quickly.
2. Only that track plays. A small orange **s** appears at the top beside the track number.
3. Tap another track twice to switch the solo to it. Tap the soloed track twice to clear the solo.

Leaving Tape for another mode also clears the solo.

## Tracks 5 to 8

With [8 Tracks](https://github.com/LaP0573/open-field-packs) v16 or newer, hold `tape` and tap `T1` to `T4` twice for tracks 5 to 8.

![Track 6 soloed with 8 Tracks](images/track-6.png)

## The stock keys still work

- A single tap still selects its track.
- Holding a track key solos that track for as long as you hold it, as on the stock Field. When you let go, the latched solo comes back.
- `shift` + a track key still mutes. A muted track stays muted while another track is soloed.

While another track is shown, the s turns grey and the solo goes on.

![Track 4 shown while track 6 stays soloed: the s is grey](images/other-track.png)

## With other packs

- **Tape Automation.** Hold `tape` for its level view: the s stays whole above it.
- **8 Tracks.** Tape Solo uses its eight-track gain list.
- **Captures.** Clear the solo before another pack captures tape audio. The solo lowers the other tracks, and a capture hears that too.

Tape Solo shares the tape's gain list with other packs from its first double tap. If the list is full, the solo does not engage and no s appears.

![Tape Automation's held view with track 2 soloed](images/tape-automation.png)

## Remove it

In the Open Field installer, untick Tape Solo under **Packs** and send the changes.

The pack's source code is private. Open Field is a separate project with its own license.
