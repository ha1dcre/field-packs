# heads

HEADS gives every tape track a tape head of its own, inside the stock Tape page. Each head has a speed, a pitch, a direction (forward, reverse or ping-pong) and an offset against the stock head. Everything else on the tape stays stock.

![HEADS edit on the stock tape with four tracks: track 2 an octave up](images/edit-four-tracks.png)

## Install

Built for OS 1.7.3 with Open Field 0.46 (base 67). Without other packs HEADS has four heads, one for each stock track. With [8 Tracks](https://github.com/LaP0573/open-field-packs/blob/main/8%20tracks/README.md) v21 it has eight.

Add [heads.pack](heads.pack) with the [Open Field installer](https://lap0573.github.io/open-field/). HEADS replaces the FOURHEAD prototype: remove `fourhead.pack` if it is installed.

## Controls

On Tape, hold **Shift** and click the **ochre** knob to switch HEADS edit on or off. Leaving Tape switches it off.

While HEADS edit is on, the four knobs set the head of the selected track. Select the track as always: T1–T4, or hold tape + T1–T4 for tracks 5–8. A strip above the tracks shows the selected head in the Field's own letters: its track and speed, its pitch, its mode and its offset, each in the colour of its knob.

| Knob | Turn | Click |
|---|---|---|
| Blue | Speed, 25 % to 400 %; the pitch follows, as on tape. Shift + turn for fine steps | Back to 100 % |
| Ochre | Pitch, −12 to +12 semitones at the same speed | Back to 0 |
| Grey | Mode: FWD, REV, PING-PONG | Next mode |
| Red | Offset against the stock head, up to 60 s either way. Shift + turn for fine steps | Offset 0 and the head back in step with the stock head |
| Red with Shift | | The head back to neutral |

A head at 100 %, 0 semitones, FWD and offset 0 is neutral: the stock tape plays that track untouched. Any other head silences its track and plays the track from its own place instead. Each such head has a small mark on its track, where it reads.

While the tape key is held, the knobs stay with 8 Tracks (volume and pan of the selected track).

![Eight heads playing at once, each mark where its head reads](images/eight-heads.png)

## What stays stock

- T1–T4 (select, hold to solo), Shift + T1–T4 (mute), marks, FX in, the in and out points and the loop, record, lift and drop, the transport and every other key.
- The heads start and stop with stock Play and Stop. They follow the stock tape's varispeed and direction. With the stock loop on, each head loops (or turns, in ping-pong) between the stock in and out points. Without it, a forward head runs on along the tape; a reverse or ping-pong head runs over its track's recording.

![The stock loop over one clip: every head plays inside it, at its own speed and direction](images/loop.png)
- A head plays its track through the track's own level, pan, mute and solo, as stock does.
- While the tape records, the heads stop and stock plays every track. An edit (lift, drop, undo) is read again by the heads.

Head settings are kept with each tape and come back after a restart. HEADS edit itself is not kept: the knobs are stock again after a restart.

![After a restart: the heads' settings for the tape are back](images/restored.png)

## Good to know

- Changes reach a playing head about 0.14 s later, the same for its track's level, mute and solo.
- Pitch uses a light two-tap shifter whose taps are lined up with each other where they cross, so a pitched head plays at about the track's level. Fast, dense material can still sound a little rough.
- Tracks 5–8 with 8 Tracks: when tape + T1–T4 holds one of tracks 5–8 (solo), only that track's head is heard. When several of tracks 5–8 are held at once, only the head of the last one pressed is heard.
- Eight heads at once read a lot of tape. The tape screen then redraws somewhat more slowly; the sound is not affected.
- Without the pack, the tape plays as stock. Nothing is written into the tape's audio.

## Compatibility

- 8 Tracks v21: eight heads. Tracks 5–8 are silenced and heard through 8 Tracks' own track gain; their level, pan and mute come from 8 Tracks.
- HEADS silences a track through Open Field's tape gain, the same list sidechain and other packs join. Their lowering still applies to tracks with a neutral head; a track with a head of its own is played by the head, which they do not lower.
