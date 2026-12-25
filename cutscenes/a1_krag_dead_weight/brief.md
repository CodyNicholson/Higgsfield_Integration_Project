# Dead-Weight: Face to Face with Krag

- **Story in one line:** The captain has climbed up Krag's own chain, and the biggest pirate in the Scrap-Winds decides he likes that, just before trying to kill him for it.
- **Plays:** Act I, mission `a1_krag`, phase "Dead-Weight". Before it: the deck fight with Hask and the winch crew. After it: the boss fight in the open cargo bay, "Just you and me, and a long way down." It only plays if the player captured the Iron Maw.
- **Length:** 34.5 seconds, 8 shots
- **Cast:** Krag and the captain (`Vane`, labelled "Captain"). Nobody else is on deck.
- **Place and light:** deck of the Iron Maw in the Scrap-Winds. Murky green haze, a small pale sun behind them, and an orange glow from the cargo bay at the right.
- **Screen sides:** the captain left, Krag and the open bay right, in every shot. That matches the in-engine scene and the fight that follows.
- **Peak:** the anchor hits the deck (about 0:21), and the captain comes straight back at him.
- **Final image:** the two men facing off, with the open drop behind Krag. Krag dies through it later.
- **Threads:** the chain (taut, creaking), the anchor (upright, raised, buried, upright), the orange glow that turns out to be the bay.

## Budget

Prices checked on 22 December 2026. `SHOOT.md` has every command, in order.

| Batch | What | Credits |
|---|---|---|
| 1. Look test | Stills 3, 2 and 5, with new takes of 2 and 5 | Done, 7.5 spent |
| 2. The other stills | 5 first frames, 1 last frame | 9 |
| 3. The meeting and the slam | Clips 3, 5 and 2 | 15 |
| 4. The rest | Clips 6, 7 and 4 | 13 |
| Left to spend, one take each | | 37 |

- **Tight version, 24 more credits before retakes:** buy all the stills and clips 2, 3 and 5 (batches 1 to 3). Make shots 4, 6 and 7 from their stills with the free methods in `SHOOT.md`.
- **If credits are left over:** make shot 1 a real clip, with the smoke and chain moving.

## Decided

The owner asked for the scene where the captain meets Krag. The rest are choices made while preparing it. The owner can still change any of them for free until batch 1.

- The scene is "Dead-Weight", their first meeting face to face. "The Salvage King", earlier in the mission, only shows the ships.
- No voices. All speech is in dialogue boxes, and mouths stay closed.
- No words change. The four lines and their order are the script's.
- Same style as the mutiny: rich ink and painted shading, moved to green haze.
- The game shows this as 6 in-engine shots. The movie replaces all of them.
- The player's ship is never shown, because it differs from player to player.
- Krag's patch covers his right eye, at the left of the picture, as in his portrait. Never mirror him. His 3D model wears the patch on the other eye, so in the game it swaps sides between the portrait and the model. The movie follows the portrait.
- Krag's face, hair, beard, shoulder plates and straps come from his portrait. His arms, gauntlet, apron, trousers and boots come from his 3D model (`bible/models/Krag.png`). The model's hair is a plain dark cap and its beard is short, so the portrait wins there.
- The captain looks as he does in the prologue movie (the owner asked for this on 23 December 2026). `board/hero.py` builds him from that movie's own pictures, and `bible/characters/CaptainHeist.png` is his design sheet. His stocky 3D model is not used.
- The clash leaves no mark on Krag, because he looks unhurt when the fight starts.
- English only. Dialogue is part of the picture, so each language would need its own movie file.

## Lessons from the heist, already applied

- One reference picture per still, never several. Every panel has the real portraits in it.
- Shot 5's last frame is an edit of its first, so the deck matches.
- Kling O3 (`budget`) for every clip: 1 credit a second, and it held faces well.
- Hands do one simple thing per shot.
- Faces, the anchor's head and the bay sit above the dialogue box.

## Pictures

`python3 board/draw.py` remakes all 16 panels for free. `board/stage.py` poses the game's own models on the real Iron Maw deck; `draw.py` adds the Scrap-Winds sky, the portraits and the effects.

## Sound

Everything is in `audio/` and free: Krag's own sting, the fight's music and the game's effects, plus `wind.wav` from the heist. `make_hits.sh` folds the stacked impact sounds into `slam_deck.wav` and `clash.wav`. The slam is timed 1.5 seconds into shot 5, so move the cues at 20.65 to 21.5 if the finished clip lands at another moment.

## Takes

Log every paid job here, including rejected ones.

| Shot | Kind | Model | Job id | Credits | File | Verdict |
|---|---|---|---|---|---|---|
| 3 | Still | nano_banana_flash | 79818ff8-bcd9-40ef-a604-c01654872caa | 1.5 | stills/shot_03_take1.png | Good. Strong match to the portrait. A stray piece of armour at the lower left, painted out for free |
| 2 | Still | nano_banana_flash | f25112d5-e858-4e36-b2a6-99fd228c0e2a | 1.5 | stills/shot_02_take1.png | Good. Thin sword widened into shot 5's cutlass for free. The cargo bay has a raised lid |
| 5 | Still | nano_banana_flash | d6cb4e21-db25-4c26-9301-e1f3293cfb3f | 1.5 | stills/shot_05_reject1.png | Rejected as made: patch on the wrong eye, captain half Krag's size, teeth showing. Repaired for free into shot_05.png |
| 2 | Still | nano_banana_flash | def781cc-b648-4ab9-8797-5a6067785f43 | 1.5 | stills/shot_02_reject1.png | Rejected as made: the captain faces us. Its deck and rail are good, so his back view was put into it for free: shot_02.png, with the hand guard recoloured brass to match shot 5 |
| 5 | Still | nano_banana_flash | 0161ad1e-ebcc-46e6-aee1-d13625b2822a | 1.5 | stills/shot_05.png | Good. Matches the prologue captain. Used as made |

The owner then turned down the captain's look in shots 2 and 5. Those versions are kept as `shot_02_v1.png` and `shot_05_v1.png`. New takes were made on 23 December from `board/shot_02_fix.png` and `board/shot_05_fix.png`, which already show the prologue captain.

`stills/repair.py` holds the free repairs: `python3 stills/repair.py board/art`. The untouched takes are kept.
