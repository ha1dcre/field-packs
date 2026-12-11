# HEADS

HEADS gives every tape track a tape head of its own, inside the stock Tape page. Each head has a speed, a pitch, a direction (forward, reverse or ping-pong) and an offset against the stock head. Everything else on the tape stays stock.

![HEADS on the stock tape with four tracks: track 4 jumps at 50 %](images/edit-four-tracks.png)

## Install

Built for OS 1.7.3 with Open Field 0.46 (base 67). Also tested with Open Field 0.48 (base 72). Without other packs HEADS has four heads, one for each stock track. With [8 Tracks](https://github.com/LaP0573/open-field-packs/blob/main/8%20tracks/README.md) v21 it has eight.

Add [heads.pack](heads.pack) with the [Open Field installer](https://lap0573.github.io/open-field/). If you installed `head.pack` or `fourhead.pack` earlier, remove it when you add HEADS. HEADS reads the tape settings saved by `head.pack` and the HEADS preview.

[Quick guide for the Open Field manual panel](manual.md).


## Controls

On Tape, hold **Shift** and click the **ochre** knob to switch HEADS on or off. **On**, every head's settings apply (speed, pitch, direction, offset, own loop, volume, jump, grain, free run) and the knobs set the selected head. **Off** is plain stock: every track plays from the stock head in the stock loop, no marks or values are shown, and the tape sounds exactly as without the pack. Switching off fades the heads out in 2.9 ms and ends free run. Off keeps every setting: on again, each head is back as it was. HEADS stays on when you leave Tape. After a restart or a tape change it starts off.

**Help** (the speech bubble key) on Tape while HEADS is on opens a five-page HEADS manual instead of Tape's help: the keys, the shift and click functions, loops and transport, the marks, and the GRAIN page. Each page shows its number (1/5 to 5/5) between two arrows top right: the blue knob turns the pages; help again, or play, stop or REC, closes it. With HEADS off, help is stock's.

![The HEADS manual, pages 1 to 5, and the GRAIN page](images/manual.png)

While HEADS is on, the four knobs set the head of the selected track. Select the track as always: T1–T4, or hold tape + T1–T4 for tracks 5–8. The selected head's values stand beside the reels in the Field's own letters, in knob order and each in its knob's colour: speed and pitch left of the left reel, mode and offset (in seconds) right of the right reel. Under a value is what its knob sets with shift: `off` under the speed, the jump amount under the pitch (ochre), the volume under the mode (grey), `loop` under the offset when the head has a loop of its own. Amounts at 0 % and volumes at 100 % are not shown. A head that is off shows its values faint. Whenever the reels are on screen (stock, 8 Tracks, every Tape Waveforms view but Big) the values stand in these corners; a second line that a track's lane would reach is left out. Only in a view without reels (Tape Waveforms' Big) do they stand in one line at the top, left and right of the timecode.

![Tape Waveforms' Big view: the values in one line at the top](images/big-view.png)

Head marks show only on a track's clips, and not while a track key is held (Tape's level screen). The Field's letters are wide, so the values go without names and ping-pong shows as `ping`.

| Knob | Turn | Shift + turn | Click | Shift + click |
|---|---|---|---|---|
| Blue | Speed on the **musical grid**: ¼, ½, ⅔, ¾, 1, 4⁄3, 1½, 2, 4 (25 % to 400 %; two steps of the knob a ratio); the pitch follows, as on tape | Speed in fine steps, free of the grid | Not taken: it goes on to Tape and other packs (Tape Waveforms steps its view) | **Off / on.** The head is switched off and the stock tape plays the track as recorded; every setting is kept, and the same click switches it on again |
| Ochre | Pitch, −12 to +12 semitones at the same speed | **Jump**, 0 to 100 % | Back to 0. **Click twice quickly: dice** | (switches HEADS on and off) |
| Grey | Mode: FWD, REV, PING-PONG | **Volume** of the head, 0 to 100 % | Next mode | **GRAIN page** of the selected head, in and out (below) |
| Red | Offset against the stock head on the **grid**: whole sixteenths of the tempo, up to 60 s either way | Offset in 1 ms steps, free of the grid | Offset 0 and the head back in step with the stock head | **Reset.** The head back to neutral (100 %, 0, FWD, offset 0, volume 100 %, no own loop, on): the track plays as stock |

A head at 100 %, 0 semitones, FWD and offset 0, with no loop of its own, is neutral: the stock tape plays that track. Any other head silences its track and plays the track from its own place instead. Each such head has a mark on its track where it reads: a 3-pixel line in the colour of its mode (blue forward, ochre reverse, grey ping-pong), edged dark and capped with a small triangle, so it never looks like the stock playhead's thin white line. The selected head's cap is wider. When a head reads outside the part of the tape the screen shows, a small arrow at that edge of its track points to where it is. The selected head's arrow is larger.

![Heads off both edges: arrows on tracks 1 and 3, track 2 in reverse on screen](images/marks.png)

- **Volume** lowers what the head plays. On a neutral head it lowers the stock track itself, so it costs nothing.
- **Own loop:** while HEADS is on, Tape's own loop keys set the selected head's loop instead of the stock one: **loop in** and **loop out** (keys 1 and 2 of the tape tricks) put the head's in or out point on the sixteenth nearest to where the stock head is now (the grid), and the **loop** key (key 3) switches the head's loop on and off, its points kept. An out before the in swaps them; a loop shorter than 64 samples, or the loop key with no out point, leaves it as it was and shows `no loop`. The stock loop does not change while HEADS is on; with HEADS off the keys are stock again. The head loops (forward, reverse or ping-pong) between its points, whatever the stock loop does. Two short marks on the track show them: grey while it loops, faint while its loop is off. Shift + red click clears them with the rest; the head then follows the stock loop again.
- **Dice** (two quick ochre clicks) rolls the head once: speed 50, 75, 100, 150 or 200 %, pitch 0, ±5, ±7 or ±12 semitones, a mode, and an offset of whole sixteenths. Volume, own loop and jump stay. It costs nothing while it plays: it only sets the knobs' values.
- **Jump** (shift + ochre turn): on every sixteenth of the tape's tempo the head jumps, with that chance, to a random sixteenth inside its loop (its own loop, else the stock loop, else the recorded part of the track), with a short crossfade. At 0 % the head plays on as set. With many heads jumping at once, each step at most one jump lands on a part of the tape not read yet; the others land on parts already read, or play on for that step, so the disk keeps up.
- **Off** (shift + blue click) is the way to hear the track as recorded for a moment: nothing is lost. **Reset** (shift + red click) is the way to start again.

While the tape key is held, the knobs stay with 8 Tracks (volume and pan of the selected track).

### GRAIN page

**Shift + grey click** opens the GRAIN page of the selected head, and closes it again. It works in every view: stock, 8 Tracks and every Tape Waveforms view, Big included. On the page the four knobs set the head's grains:

| Knob | Turn | Click |
|---|---|---|
| Blue | **Size** of a grain, 20 to 500 ms (5 ms steps up to 100 ms, then 20 ms) | – |
| Ochre | **Grain pitch**, −12 to +12 semitones, on top of the head's own pitch and speed | Back to 0 |
| Grey | **Scatter**: grains start at random up to half of it before or after the head, 0 to 1 s | Back to 0 |
| Red | **Mix**, dry head to grains, 0 to 100 % in 5 % steps. **0 is grain off** | Back to 0 |

Each head plays two grains at once, half a grain apart, each shaped by a smooth (Hann) window, so together they hold the level: no gaps and no jumps where one grain ends and the next begins. Each new grain starts where the head is (plus its scatter) and is lined up with the grain sounding at full, so the two do not cancel. Each grain reads at its own rate: the head's speed and pitch times the grain pitch. Without scatter and grain pitch the grains play exactly the plain head; scatter smears it in time, grain pitch shifts it, the mix sets how much of it you hear against the plain head. The grains follow the head's direction, loop and jumps.

The page shows `grain` and the head number above the left reel and the four values in the knob corners in their colours (size and pitch left, scatter and mix right); in Tape Waveforms' Big, `grain` and the four values stand in the top line. A head with mix 0 shows them faint. T1–T8 still pick the head; the page stays open for the next head. Off the page, a head with grains shows `gr` and its mix under the mode. Mix 0 is the plain head, sample for sample. The dice sets light grains (mix 25 or 50) one roll in four.

![The GRAIN page while playing: in the corners (8 Tracks + Waveforms) and in Big's top line](images/grain-page.png)

### The musical grid

The grid is the tempo's sixteenth (TE's tempo, as the stock tape's bars and beats count it from the tape's start): four to a beat. Coarse speed turns step through musical ratios, coarse offset turns move in sixteenths, the own loop's points land on sixteenths, the dice rolls offsets in sixteenths and musical speeds, and jumps land on sixteenths on each sixteenth. So heads stay in phase with the beat across bars: a 1-bar own loop at 2 plays twice a bar, an offset of a beat stays a beat. ⅔ and 4⁄3 are rounded to the speed's resolution (0.2 % and 0.1 % off) and drift slowly; the other ratios are exact. Shift + turn is free of the grid (fine speed, 1 ms offset). The grid is always on: there is no switch, shift is the way off it. A value set earlier or with shift snaps to the grid at the next coarse turn. When the tempo changes, values already set stay where they are.

### Transport while HEADS is on

| Key | HEADS on, tape stopped | In free run | Stock tape playing |
|---|---|---|---|
| Play | **Free run** | **Restart all** | stock |
| Shift + stop | **Stock play** (TE's own start of the tape: heads follow, clock and MIDI start as with Play) | **Stock play** (free run ends) | stock |
| Stop | stock | ends free run | stock |
| Shift + loop in (tape trick 1) | – | **Restart all** | **Restart all** |
| Shift + play | stock reverse play | stock reverse play (free run ends) | stock |
| REC, REC + play, armed (shift + REC) + play | always stock: recording is untouched | REC ends free run, stock records | stock |

With HEADS off every key is stock, Play included. Stock's own shift + stop (it steps Tape's grid) still works while the tape plays, and with HEADS off. Any Play with REC held or armed, or while a take runs, goes on to stock untouched, so recording works exactly as without HEADS. Outside Tape the keys are stock.

**Restart all** (shift + loop in, or Play again in free run) sends every head back to its start in step, with the usual short crossfade, no click: a head with its own loop on to its loop's in (its out when it plays reverse), every other head to the stock head plus its offset. In free run that is where free run began; under stock play it is the stock head now. Shift + loop in does nothing in stock (checked on stock: the screens and the sound are the same with and without it, stopped and playing), and Tape Waveforms and 8 Tracks do not take it.

**MIDI clock and sync.** Free run does not move the stock tape, so nothing of the stock transport goes out over MIDI: no MIDI Start, no song position. In BEAT MATCH and the PO / 1/16 syncs the Field's clock keeps ticking as it does with the tape stopped; in FREE and MIDI SYNC it sends no clock at all. For gear that follows the Field's transport, play with **shift + stop**: that is TE's own start of the tape, so Start, song position and clock go out as with stock Play.

### Free run

While HEADS is on, with the stock tape stopped, **Play** starts free run (shift + play stays Tape's reverse play, shift + stop is stock play): the heads play on their own while the stock tape stands still. The stock head and the screen do not move; only the heads' marks do. Every track with clips plays, each through its track's level, pan, mute and solo: a track with a head of its own as set, every other track at 100 % from where the stock head stands (with its head's volume; a head that is off plays its track as recorded). `free` stands above the speed (in Tape Waveforms' Big, first in the top line), and the stock playhead (its line over the ruler and the tracks, and its ring on the ruler) is hidden: standing still, it says nothing, and each track shows only its own head's mark. Moving the stock head starts every track again from there. Outside free run the stock playhead is shown as always.

- **Stop** ends free run with a short fade.
- **Play** again restarts every head from where free run began (restart all).
- **Shift + stop** ends free run, the stock tape plays from where its head stood, and the heads go on with it as always.
- **REC** ends free run at once with a short fade and goes on to stock untouched: arming and recording are stock's. Nothing starts again after the recording.
- Free run is not kept: after a restart, or on another tape, the tape is stopped as always.

![Free run: the stock tape stopped, every track playing with its own mark, `free` beside the left reel, no stock playhead](images/free-run.png)

![Eight heads, each jumping at 100 %](images/eight-heads.png)

![Track 2 off: its values faint, the stock track plays](images/off.png)

![Two quick ochre clicks: the dice rolled track 1](images/dice.png)

## What stays stock

- T1–T4 (select, hold to solo), Shift + T1–T4 (mute), marks, FX in, the in and out points and the loop, record, lift and drop, Stop, shift + play and every other key. Play and shift + stop are swapped while HEADS is on (above); with HEADS off they are stock.
- The heads start and stop with the stock tape (stock play is shift + stop while HEADS is on; Play is free run). They follow the stock tape's varispeed and direction. With the stock loop on, each head loops (or turns, in ping-pong) between the stock in and out points. Without it, a forward head runs on along the tape; a reverse or ping-pong head runs over its track's recording.

![Track 3 with its own ping-pong loop, set with Tape's loop keys while HEADS is on: two grey marks on its row, `loop` under the offset](images/loop.png)
- A head plays its track through the track's own level, pan, mute and solo, as stock does.
- While the tape records, the heads stop (free run too) and stock plays every track. An edit (lift, drop, undo) is read again by the heads.

Head settings, own loop points and whether they loop, volumes, jump amounts, grain settings and which heads are off are kept with each tape and come back after a restart. Whether HEADS is on is not kept: after a restart it is off and the tape is stock until you switch it on.

![After a restart: the heads' settings for the tape are back](images/restored.png)

## Good to know

- Changes reach a playing head about 0.14 s later, the same for its track's level, mute and solo.
- Pitch uses a light two-tap shifter whose taps are lined up with each other where they cross, so a pitched head plays at about the track's level. Fast, dense material can still sound a little rough.
- Tracks 5–8 with 8 Tracks: when tape + T1–T4 holds one of tracks 5–8 (solo), only that track's head is heard. When several of tracks 5–8 are held at once, only the head of the last one pressed is heard.
- Eight active heads with grains can slow down the Tape display, especially in the Big view. The emulator stress test ran without audio underruns.
- Without the pack, the tape plays as stock. Nothing is written into the tape's audio.

## Compatibility

- 8 Tracks v21: eight heads. Tracks 5–8 are silenced and heard through 8 Tracks' own track gain; their level, pan and mute come from 8 Tracks.
- HEADS silences a track through Open Field's tape gain, the same list sidechain and other packs join. Their lowering still applies to tracks with a neutral head; a track with a head of its own is played by the head, which they do not lower.
