# For the Free Skies

- **Story in one line:** Cassian picks one ship out of a whole fleet and shoots her down, and the captain's fight becomes personal.
- **Plays:** Act IV, mission `a4_final`, phase "For the Free Skies". Before it: Ria offers to draw the Gale's guns while the captain closes in. After it: the sky battle against the Gale.
- **Length:** 34 seconds, 10 shots
- **Cast:** Cassian (`CassianAdmiral`), Ria (`CaptainRia`), Lyra (`Lyra`), the captain (`Vane`, labelled "Captain")
- **Place and light:** open sky inside the maelstrom. Purple storm light, then the orange of gunfire and burning wood.
- **Screen sides:** the Gale and Cassian left, looking right. Ria in the middle, flying right. Lyra and the captain right, looking left. Every shot travels left to right.
- **Peak:** shot 6, at 0:17. Ria's line, with no music at all.
- **Final image:** the captain's eyes on the Gale.
- **Threads:** the light of the guns, which reaches Ria's face, then Lyra's, then the captain's, and fades each time. The music, which stops when she's hit and only comes back for the captain.

## Why this scene

It's the only death of a friend in Act IV, and the reason for "Ria's dead, Cassian. You picked her out of a whole fleet." later in the chapter. In the game it's ships only. We never see Ria's face, or Lyra's when she shouts.

## Budget

Prices are Kling O3 at 1 credit a second and stills at 1.5. `SHOOT.md` has the checked price and every command, in order.

| Batch | What | Credits |
|---|---|---|
| 1. Look test | Stills 4, 1 and 8 | 4.5 |
| 2. The other stills | 7 first frames, 2 last frames | 13.5 |
| 3. Ria | Clips 6, 5 and 4 | 11 |
| 4. The rest | Clips 7, 3, 8 and 1 | 13 |
| Total, one take each | | 42 |

- Shots 2, 9 and 10 are free camera moves over their stills.
- **Tight version, 29 credits before retakes:** buy batches 1 to 3. Make the other shots from their stills with the free methods in `SHOOT.md`.

## Decided

The owner can still change any of these for free until batch 1.

- No voices. All speech is in dialogue boxes, and mouths stay closed. Lyra's lips are parted, but don't move.
- **Every line is the script's own words, and none are cut.**
- **Ria isn't sacrificing herself.** Cassian targets her. In shot 4 she's looking the other way when the guns light her face, and she says her line after she's hit.
- **We never see her die.** Her last close-up is brave, and then the ship falls into the clouds from far away. A small cut and soot, and no fire on her.
- **The captain's ship is never shown**, only a plain rail and some rope, because players choose their own ship.
- The captain wears his prologue outfit, like the other movies.
- The Gale is crimson, black and gold, as in this chapter of the game. The older movies show her cream and red, before Cassian repainted her.
- Cassian wears the harness from the War Room movie, and both swords.
- Ria's and Lyra's portraits smile, so their dialogue boxes here use the same portraits with serious faces.
- Never mirror Cassian, Ria or the captain. Cassian's scar and Ria's shaved side are at the left of the picture.
- Same style as the other movies: rich ink and painted shading.
- English only. Dialogue is part of the picture, so each language would need its own movie file.

## Lessons from earlier movies, already applied

- One reference picture per still. Every panel has the real portraits or the game's own ships in it.
- Ria's burning close-up is an edit of her first still, so her face and clothes match.
- Hands do one simple thing per shot: hold a wheel, or hold a rail.
- Straight cuts everywhere, so no clip needs extra paid seconds.

## Pictures

`python3 board/draw.py` remakes all 20 panels for free. `board/stage.py` renders the game's ships and decks. `board/faces.py` cuts out Ria and Lyra and makes their serious faces.

## Sound

Everything is in `audio/` and free: the game's own music and effects, plus wind and two whistles made with ffmpeg. `make_loops.sh` makes them all.

- "The Sovereign Descends" is already playing before this scene in the game. It cuts out when Ria sees the guns, stays out for 14 seconds, and returns low when the Gale comes through the smoke.
- If the finished clips move, shift these cues: 8.0 `volley`, 11.0 `volley_far`, 11.1 `whistle`, 12.92 `hit`, 21.0 `fall`, 23.3 `boom_far`.

## Takes

Log every paid job here, including rejected ones.

| Shot | Kind | Model | Job id | Credits | File | Verdict |
|---|---|---|---|---|---|---|
