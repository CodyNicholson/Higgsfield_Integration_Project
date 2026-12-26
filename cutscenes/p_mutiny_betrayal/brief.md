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
| 1 | Still | grok_imagine_image | — | — | shot_01_reject1.png | Rejected: initial pass redone to match First Mate back view and hatch framing |
| 1 | Still | grok_imagine_image | — | — | shot_01.png | Good (approved by owner) |
| 2 | Still | grok_imagine_image | — | — | shot_02.png | Good (approved by owner) |
| 3 | Still | grok_imagine_image | — | — | shot_03.png | Good (approved by owner) |
| 4 | Still | grok_imagine_image | — | — | shot_04.png | Good (approved by owner) |
| 4 end | Still | grok_imagine_image | — | — | shot_04_end.png | Good (approved by owner) |
| 5 | Still | grok_imagine_image | — | — | shot_05.png | Good (approved by owner) |
| 6 | Still | grok_imagine_image | — | — | shot_06.png | Good (approved by owner) |
| 7 | Still | grok_imagine_image | — | — | shot_07.png | Good (approved by owner) |
| 7 end | Still | grok_imagine_image | — | — | shot_07_end.png | Good (approved by owner) |
| 8 | Still | grok_imagine_image | — | — | shot_08_reject1.png | Rejected: used 2D airship icon instead of 3D Blender models |
| 8 end | Still | grok_imagine_image | — | — | shot_08_end_reject1.png | Rejected: used 2D airship icon instead of 3D Blender models |
| 8 end | Still | grok_imagine_image | — | — | shot_08_end_reject2.png | Rejected: interim 3D model pass replaced by final framing above caption safe zone |
| 8 | Still | grok_imagine_image | — | — | shot_08.png | Good (approved by owner; built from 3D `SM_Ship_SovereignGale` and `SM_Ship_ArmadaFrigate` renders) |
| 8 end | Still | grok_imagine_image | — | — | shot_08_end.png | Good (approved by owner; built from 3D renders, cleanly above bottom 155 px caption area) |
| 1 | Clip | grok_imagine_video (720p, 5 s) | `b533fdd2` | — | shot_01.mp4 | Good. All four crew and single tankards hold, First Mate stays back-to-camera, pennant drops limp, hatch stays shut, mouths closed |
| 2 | Clip | grok_imagine_video (720p, 5 s) | `647a4ba5` | — | shot_02.mp4 | Good. Tobin's warmth fades, eyes climb to slack sail then slide right, sail and pennant stay dead still, mouth closed |
| 3 | Clip | grok_imagine_video (720p, 4 s) | `93e9be2c` | — | shot_03.mp4 | Good. Cassian raises single tankard cleanly in one hand above hat and holds in frame, scar/plume/strap hold, mouth closed |
| 4 | Clip | grok_imagine_video (720p, 3 s, flf) | `ac23e1a5` | — | shot_04.mp4 | Good. Blast throws planks, Tobin and First Mate (back-to-camera) stagger back, Cassian holds wheel steady, black smoke rolls right-to-left into `shot_04_end.png` |
| 5 | Clip | grok_imagine_video (720p, 7 s) | `d6983c13` | — | shot_05_reject1.mp4 | Rejected: Morrow's mouth parted slightly around 4.5–5.5 s |
| 5 | Clip | grok_imagine_video (720p, 7 s) | `1d22b271` | — | shot_05.mp4 | Good. Smoke clears left uncovering deck rail and sunset, pistol holds level pointing left, firelight flickers in goggles, lips stay firmly closed throughout |
| 6 | Clip | grok_imagine_video (720p, 4 s) | `2b794933` | — | shot_06.mp4 | Good. Cassian stares right, fire flares at right, eyes drop toward deck below, scar and plume hold, mouth closed |
| 7 | Clip | grok_imagine_video (720p, 5 s, flf) | `0b17b213` | — | shot_07.mp4 | Good. Odessa raises single lantern and looks up, wrench stays clear on iron door, crystal holds cyan shape until final second then bursts into clean orange fireball covering her into `shot_07_end.png` |
| 8 | Clip | grok_imagine_video (720p, 9 s, flf) | `845722cc` | — | shot_08.mp4 | Good. Slow pull back, straight vertical black smoke column, Sovereign Gale dips nose-down, two blue-and-white Armada Frigates glide out side-by-side; exactly three ships throughout |
