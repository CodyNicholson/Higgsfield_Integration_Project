# The Mutiny: Betrayal

- **Story in one line:** A crew is toasting its last job when one of their own blows the hatch and hands them to the Empire.
- **Plays:** Prologue II, mission `p_mutiny`, phase "The Mutiny". Before it: the exterior shot that ends "Aboard the Gale". After it: the in-engine shot of soldiers on deck, "Round them up."
- **Length:** 38.75 seconds, 8 shots
- **Cast:** Cassian (`CassianPirate`), Morrow, Mirren, Tobin, Odessa. The First Mate (`Vane`), seen only from behind.
- **Place and light:** deck of the Sovereign Gale at sunset, as in the game. Sun from screen left. After the blast, fire from screen right.
- **Screen sides:** Tobin and Cassian left or centre. Mirren, the hatch, Morrow, smoke and fire right. Every deck camera stays on the crew's side of the line between helm and hatch.
- **Peak:** Morrow and the pistol come out of the smoke (about 0:16).
- **Final image:** the Gale small and burning, two warships above her.
- **Threads:** the pennant (flying, sagging, dead), the tankard (raised, highest, falling), smoke moving right to left.
- **Echo of the heist:** there, Morrow saved the First Mate twice. Same goggles, same gloves, now black with powder.

## Budget

Prices checked on 22 December 2026. `SHOOT.md` has every command, in order.

| Batch | What | Credits |
|---|---|---|
| 1. Look test | Stills for shots 3, 5 and 1 | 4.5 |
| 2. The other stills | 5 first frames, 3 last frames | 12 |
| 3. The betrayal | Clips 5, 6 and 4 | 14 |
| 4. The rest | Clips 3, 7, 1, 2 and 8 | 28 |
| One take of everything | | 58.5 |
| With retakes, going by the heist | | about 79 |

- **Tight version, about 36 credits before retakes:** buy all the stills and clips 3, 4, 5 and 7. Make shots 1, 2, 6 and 8 from their stills with the free methods in `SHOOT.md`. Shot 6 then needs one more still.
- **If credits are left over:** a 3-second close-up of the First Mate's face after shot 5, about 4.5 credits. The heist made him Morrow's friend, and this scene never shows him react. Work from the close-up in `bible/characters/CaptainHeist.png`.

## Decided

The owner asked for this scene to be prepared next. The rest are choices made while preparing it. The owner can still change any of them for free until batch 1.

- No voices. All speech is in dialogue boxes, and mouths stay closed, as in the heist.
- The style follows the finished heist movie (rich ink, painted shading), moved to sunset.
- Morrow's line is "You always said one last job, Captain. This one's mine." The owner chose it on 22 December 2026. The game has it too, along with Cassian's "One last job" in "Aboard the Gale" and Morrow's Act IV line that quotes it.
- Two lines swap places. The script goes Morrow, Odessa, Cassian; the movie goes Morrow, Cassian, Odessa. Swapping them changes no words. It keeps the two men face to face, and lets the engine-room fireball become the fireball outside.
- The owner changed Mirren's opening line on 23 December 2026, here and in the game, to "Two patrols sunk and hull full of the Empire's gold! Drinks are on the Empire!"
- The movie replaces the first 8 in-engine shots, and the rest stay. See the hand-off notes in `SHOOT.md`.
- Two quiet hints that Cassian sold them out: he glances at the hatch during the toast, and he is the only one the blast doesn't move.
- The First Mate is seen only from behind, so the scene belongs to Morrow and Cassian.
- Full-body outfits come from the game's default 3D models (the owner's idea), in `bible/models/`. Faces and everything above the chest still come from the portraits. Tobin gains his model's navy greatcoat.
- The First Mate looks as he does in the finished heist movie, as in the Krag video (the owner asked for this on 23 December 2026). His panels use that movie's own back view, and `bible/characters/CaptainHeist.png` is his design sheet. His stocky 3D model is not used.
- Odessa's "jammed the hatch" is the iron door in the engine room, with a wrench through its wheel. Morrow comes out of the deck hatch.
- Morrow's pistol is already level when the smoke clears. Raising it on screen risks the extra arms we got in the heist.
- English only. Dialogue is part of the picture, so each language would need its own movie file.

## Lessons from the heist, already applied

- One reference picture per still, never several. Close-ups use the storyboard panel, which has the real portrait in it.
- Shot 4 is an edit of shot 1's picture, so the deck and the crew match.
- Kling O3 (`budget`) for every clip: 1 credit a second, and it held faces well.
- Hands do one simple thing per shot.
- The hatch, the tankard and the pistol sit above the dialogue box.

## Sound

Everything is in `audio/` and free: game music and effects, plus `wind.wav` from the heist. `make_blasts.sh` folds the stacked explosion sounds into `blast_deck.wav` and `blast_core.wav`, so the movie passes the loudness check. The `temp_` files were placeholders for an early version with voices and are no longer used.

## Takes

Log every paid job here, including rejected ones.

| Shot | Kind | Model | Job id | Credits | File | Verdict |
|---|---|---|---|---|---|---|
