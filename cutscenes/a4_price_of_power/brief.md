# The Price of Power

- **Story in one line:** Beaten and on his knees, Cassian turns the Emperor's weapon on himself rather than give up.
- **Plays:** Act IV, mission `a4_final`, phase "The Price of Power". Before it: the first fight with Cassian, beside the Gale's failing Lift-Core. After it: the second fight, against his transformed self.
- **Length:** 42 seconds, 10 shots
- **Cast:** Cassian (`CassianAdmiral`, then `CassianUnleashed`), the captain (`Vane`, labelled "Captain")
- **Place and light:** the Lift-Core chamber of the Sovereign Gale, with the deck tilting. A huge cracked cyan crystal lights everything. Storm outside.
- **Screen sides:** Cassian left, the captain right, in every shot, as in the War Room movie.
- **Peak:** shot 6, at 0:23, when the current takes him.
- **Final image:** the first shot the other way round. Cassian towers and the captain is the one below, blocking.
- **Threads:** the harness from the War Room, the two swords on his back that nobody mentions until he draws them, and crimson, his old pirate colour, which burns away.

## Why this scene

It's the runner-up from when the War Room was chosen. It pays off that movie: there he shows off the harness, here we see what it costs. It's also the game's only on-screen transformation of a man we care about, and the game can only swap one model for another.

## Budget

Prices are Kling O3 at 1 credit a second and stills at 1.5. `SHOOT.md` has the checked price and every command, in order.

| Batch | What | Credits |
|---|---|---|
| 1. Look test | Last frame of 6, stills 1 and 3 | 4.5 |
| 2. The other stills | 8 first frames, 3 last frames | 16.5 |
| 3. The transformation, the tired moment and the clash | Clips 6, 9 and 10 | 13 |
| 4. The rest | Clips 5, 4, 7, 2, 8 and 1 | 27 |
| Total, one take each | | 61 |

- Shot 3 is a free camera move over its still. Clip 5 is bought at 5 seconds, not 4, because it runs on under the flash into shot 6.
- **Tight version, 34 credits before retakes:** buy batches 1 to 3. Make the other shots from their stills with the free methods in `SHOOT.md`.
- **Dearer option:** shot 6 in Seedance is 35 credits instead of 5. Only if Kling fails twice, and only with a yes.

## Decided

The owner can still change any of these for free until batch 1.

- No voices. All speech is in dialogue boxes, and mouths stay closed. Transformed Cassian clenches his teeth, as in his portrait.
- **Every line is the script's own words, and none are cut.** Long lines are split across two boxes. "Let's see what the Emperor's lightning is good for!" plays over the captain's face, so the transformation itself has no words.
- **The captain wears his prologue outfit**, like the other movies. The game's default in Act 4 is the Admiral outfit with a plumed hat. The headband keeps a pirate facing an admiral, not two men in gold epaulettes.
- New to the movie: the dial on the harness, his hand turning it, the burns on his hand, and the moment in shot 9 when his anger drops. None of them has words. Later he says "I can't shut it off", so nothing here shows him turning it back.
- The two curved swords are on his back from the first shot. In the game they simply appear.
- His crimson cape burns away, because his second 3D model has none.
- His burns glow under the skin. No blood.
- The name card "CASSIAN, SOVEREIGN WARLORD" is left out.
- Never mirror Cassian or the captain. Cassian's scar is at the left of the picture.
- Same style as the other movies: rich ink and painted shading.
- English only. Dialogue is part of the picture, so each language would need its own movie file.

## Lessons from earlier movies, already applied

- One reference picture per still. Every panel has the real portraits in it.
- Cassian's two portraits share one pose, so shot 6 starts and ends on the same framing. Its last frame is made first, because that's the harder face.
- Prompts say "We see only his back. Never turn him around", because Higgsfield turned the captain round in Krag shot 2.
- Hands do one simple thing per shot. The dial has no numbers, because video models garble them.
- Lightning never crosses his face.

## Pictures

`python3 board/draw.py` remakes all 20 panels for free. `board/stage.py` renders the game's chamber, swords and small figures. `board/faces.py` cuts out his transformed portrait and makes the tired face for shot 9.

## Sound

Everything is in `audio/` and free: the game's own music and effects. `make_loops.sh` makes the longer background sounds, the three big hits (`surge`, `fury`, `clash`) and the `score_` copies of "Cassian's Ascension".

- "Cassian's Reckoning" stops dead when he reaches for the dial. After half a second of near silence, "Cassian's Ascension" starts, drops low for his tired moment, and comes back for the clash.
- The opening is quieter than the transformation on purpose. The build keeps that only while the mix's sharp peaks stay low. If a peak is too high, it levels everything to the same loudness. So turn a sound up a little at a time, and compare the opening with 0:26 afterwards.
- If the finished clips move, shift these cues: 21.4 and 22.05 (dial), 23.45 `surge`, 36.75 `fury`, 40.9 `clash`.

## Takes

Log every paid job here, including rejected ones.

| Shot | Kind | Model | Job id | Credits | File | Verdict |
|---|---|---|---|---|---|---|
| 6 | Still (last frame) | nano_banana_flash | 71db9960-b9f1-40ff-b194-1203e3575584 | 1.5 | stills/shot_06_end_reject1.png | Cassian is right: hair, scar, teeth, one harness, no cape. Lightning and embers are not: the model copied the panel's drawn zigzags as straight lines. Rejected 2026-12-24. The retake starts from `board/shot_06_end_ref.png` with a new prompt |
| 1 | Still | nano_banana_flash | 711f1ea8-f910-493f-87c1-1b7ebce4a278 | 1.5 | stills/shot_01.png | Good. Sides, scar, sword grips, cracked crystal and the captain's back are right. Cassian looks towards us more than up at the captain, and his head is a little large for his body |

After the first take, every still that starts from a panel was given a `_ref` version of it, without drawn cracks, lightning or embers. The prompt asks for those instead. Shot 1 was made this way and its cracks look natural. The storyboard panels didn't change.
