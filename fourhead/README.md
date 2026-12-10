# fourhead

FOURHEAD is an alternate Tape page for playing eight tracks independently. Each track has its own stereo playhead, speed, direction and loop points. All eight can play at once. The display shows four lanes at a time, with actual tape waveforms and a bank switch that leaves playback running.

![Tracks 1 through 4 with separate speeds and loop boundaries](images/tracks-1-to-4.png)

## Install

The v1 prototype was tested on OS 1.7.3 with Open Field 0.46 (base 67). It shows four lanes on stock Tape and all eight when [8 Tracks](https://github.com/LaP0573/open-field-packs/blob/main/8%20tracks/README.md) provides tape-map API 1. Tested with add-on versions 14 and 21. You can keep v21 installed.

Add [fourhead.pack](fourhead.pack) with the [Open Field installer](https://lap0573.github.io/open-field/) or place it in the emulator disk's `user/pk` folder before boot.

## Controls

On Tape, hold **Shift** and click **ochre** to open or close FOURHEAD.

| Control | Action |
|---|---|
| T1–T4 | Select a track in the visible bank |
| Shift + blue click | Switch between tracks 1–4 and 5–8 when available |
| Play / Stop | Start all tracks with clips on the loaded tape, or stop all heads |
| Shift + Play / Stop | Start or stop the selected head if its track has clips |
| Blue turn / click | Scrub / toggle the selected loop |
| Ochre turn / click | Set rate from 25% to 400% / reverse direction |
| Grey turn / click | Move loop in / set loop in at the head |
| Red turn / click | Move loop out / set loop out at the head |

Hold **Shift** while turning for smaller steps. **LOAD** shows while FOURHEAD reads the starting audio. Populated tracks start together once ready, including tracks in the other bank. Empty tracks stay silent. The current head positions, loops, rates, directions and selected track are saved per tape. Reopening the unit restores them in Stop.

![Tracks 5 through 8 while playback continues](images/tracks-5-to-8.png)

## Audio and compatibility

FOURHEAD reads existing audio and stops its transport when you leave the page. Return to stock Tape to record or edit the reel. The prototype sums its lanes into the master before its effects at fixed per-lane gain. Its playback does not follow stock track pan, level, mute or solo. Tape Waveforms can remain installed and still draws on the stock Tape page.

FX Train stays on **Mixer → T3**. Choose **Train** in the master FX list with **Shift + T3** from the master FX page. The emulator ran all eight heads through four active [FX Train](https://github.com/LaP0573/open-field-packs/tree/main/fx%20train) v29 wagons in the order Delay → Punch → Delay → Delay. FX Train's master budget still governs the effect combinations it accepts.

![The master FX Train with all four wagons active](images/fx-train.png)

The emulator runs covered eight populated tracks at matching and mixed speeds, eight 4× short loops in both directions, and a cold restart. The 12.2 MiB PCM cache buffers up to about four seconds per track before it has to stream ahead. Long, fast, simultaneous reads depend on disk throughput. Device testing is pending.

[4× loop playback](images/eight_fast.png) · [Settings after restart](images/restored.png)
