# The Prime Lift-Core

- **Story in one line:** Losing the fight, the Emperor takes the Prime Core's power straight into himself, and the whole sky bends to him.
- **Plays:** Act V, mission `a5_emperor`, phase "The Prime Lift-Core". Before it: the first fight with the Emperor in his throne hall. After it: the last fight, against his transformed self. Like the fights round it, it only plays if the player boarded the Sun-Throne (`boardOnly`).
- **Length:** 41.5 seconds, 10 shots
- **Cast:** Emperor Corvus (`Emperor`, then `EmperorAscendant`), the captain (`Vane`, labelled "Captain"), Rachit (`Rachit`)
- **Place and light:** an open marble throne hall on top of the Sun-Throne. Calm blue and gold daylight, which turns into a dark blue hurricane.
- **Screen sides:** the Emperor and the Core left, looking right. The captain and Rachit right, looking left. In every shot.
- **Peak:** shot 7, at 0:27.8. His eyes open, solid gold, after two seconds of near silence.
- **Final image:** the framing of shot 1 again. Now he towers over them, and they don't step back.
- **Threads:** the sky, which goes from calm to hurricane. The hum of the Core, which climbs from the moment he touches it and stops dead when he shuts his eyes.

## Why this scene

It's the climax of the captain's campaign, just before the last fight. In the game, one model is swapped for another behind a flash.

## How it differs from The Price of Power

Both scenes are a man taking in Lift-Core power, one act apart, and Rachit's line links them. They must not look the same.

| | Cassian | The Emperor |
|---|---|---|
| How | Turns a dial on a harness | Lays his palm on the Core itself |
| Face | Pain, clenched teeth | Calm, eyes closed |
| Body | Burns, scars, cape on fire | Robe hardens into armour, and he floats |
| Colour | Cyan and burning red | Cyan and gold |
| Place | A dark, cracked engine room | An open hall, with the whole sky |
| Sound | A roar | Silence, then the storm |

## Budget

Prices are Kling O3 at 1 credit a second and stills at 1.5. `SHOOT.md` has the checked price and every command, in order.

| Batch | What | Credits |
|---|---|---|
| 1. Look test | Stills 9, 5 and 1 | 4.5 |
| 2. The other stills | 7 first frames, 3 last frames | 15 |
| 3. The transformation | Clips 7, 8 and 9 | 13 |
| 4. The rest | Clips 6, 10, 5, 1 and 3 | 20 |
| Total, one take each | | 52.5 |

- Shots 2 and 4 are free camera moves over their stills.
- **Tight version, 32.5 credits before retakes:** buy batches 1 to 3. Make the other shots from their stills with the free methods in `SHOOT.md`.

## Decided

The owner can still change any of these for free until batch 1.

- No voices. All speech is in dialogue boxes, and mouths stay closed. Rachit's lips are parted, but don't move.
- **Every line is the script's own words, and none are cut.** Rachit's long line is split over two boxes.
- The game's "CORVUS, ASCENDANT" name banner isn't in the movie.
- The Emperor holds no weapon here. He puts his bare power on show, and gets his swords in the fight.
- The captain wears his prologue outfit, like the other movies. His cutlass is already out, because the scene starts mid-fight.
- Rachit always wears his crimson coat here.
- Never mirror Rachit or the captain. Rachit's light tube and the captain's headband knot are at the right of the picture.
- Same style as the other movies: rich ink and painted shading.
- English only. Dialogue is part of the picture, so each language would need its own movie file.

## Lessons from earlier movies, already applied

- One reference picture per still. Every panel has the real portraits in it.
- The Emperor's opening eyes are an edit of his first still, so his face matches.
- The small figures come from the game's stubby models, so every wide shot asks for natural adult proportions.
- Hands do one simple thing per shot: rest on the crystal, or hold up a palm.
- Straight cuts everywhere, so no clip needs extra paid seconds.

## Pictures

`python3 board/draw.py` remakes all 20 panels for free. `board/stage.py` renders the game's hall, ship and figures. `board/faces.py` cuts out the Emperor and Rachit and makes the closed and glowing eyes.

## Sound

Everything is in `audio/` and free: the game's own music and effects, plus wind and a rising hum made with ffmpeg. `make_loops.sh` makes them all.

- "Sovereign Judgment", the song of the fight before, fades out under Rachit. "Shattered Crown", the song of the fight after, starts when his feet leave the floor.
- If the finished clips move, shift these cues: 9.5 `touch`, 24.4 `skybreak`, 27.8 `PurifyChime` (his eyes open), 29.46 `ascend`, 39.7 `LightningCrack`.

## Takes

Log every paid job here, including rejected ones.

| Shot | Kind | Model | Job id | Credits | File | Verdict |
|---|---|---|---|---|---|---|
