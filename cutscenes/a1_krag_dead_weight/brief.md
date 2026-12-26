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
| 1 | Still | Grok Imagine | - | 0 | stills/shot_01.png | Good. 3D `SM_Ship_IronMaw` translated into inked comic style with taut chain, smoke, and whirlpool |
| 4 | Still | Grok Imagine | - | 0 | stills/shot_04.png | Good. Captain close-up profile matching `CaptainHeist.png` with faint closed-mouth smirk and winch behind |
| 5 | End still | Grok Imagine | - | 0 | stills/shot_05_end_reject1.png | Rejected: phantom extra anchor head remained on the crane post at upper right |
| 5 | End still | Grok Imagine | - | 0 | stills/shot_05_end.png | Good. Clean continuity from `shot_05.png`; anchor buried in smashed deck planks, bare crane post |
| 6 | Still | Grok Imagine | - | 0 | stills/shot_06.png | Good. Brass-guard cutlass locked against anchor shaft with orange sparks; both mouths closed |
| 7 | Still | Grok Imagine | - | 0 | stills/shot_07.png | Good. Krag alone looking left with cold amused stare, closed mouth, anchor in right fist, gauntlet open |
| 8 | Still | Grok Imagine | - | 0 | stills/shot_08_reject1.png | Rejected: captain rendered in a short-sleeve t-shirt instead of navy coat-shirt over cream shirt |
| 8 | Still | Grok Imagine | - | 0 | stills/shot_08.png | Good. High wide shot with full outfits, winch, crates, and open orange-edged cargo bay over whirlpool |
| 1 | Clip (4s) | Grok Imagine Video (720p) | - | 0 | shots/shot_01.mp4 | Good. Smooth push-in on Iron Maw, smoke drifting upper left, chain taut, whirlpool turning |
| 2 | Clip (6s) | Grok Imagine Video (720p) | - | 0 | shots/shot_02.mp4 | Good. Slow drift past captain's shoulder toward Krag; closed mouth, steady stance |
| 8 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_08.mp4 | Good. Smooth high pull-back over both men and the swirling open cargo bay |

The owner then turned down the captain's look in shots 2 and 5. Those versions are kept as `shot_02_v1.png` and `shot_05_v1.png`. New takes were made on 23 December from `board/shot_02_fix.png` and `board/shot_05_fix.png`, which already show the prologue captain.

`stills/repair.py` holds the free repairs: `python3 stills/repair.py board/art`. The untouched takes are kept.
| 3 | Clip (6s) | Grok Imagine Video (720p) | - | 0 | shots/shot_03_reject1.mp4 | Rejected after review: mouth stayed closed during close-up dialogue |
| 4 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_04_reject1.mp4 | Rejected after review: mouth did not speak during dialogue and opened into a grin at the end |
| 5 | Clip (3s FLF) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject1.mp4 | Rejected after review: captain stayed braced instead of dive-rolling out of the anchor's path |
| 6 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_06_reject1.mp4 | Rejected after review: Krag's clawed left gauntlet turned into a normal glove and blade/shaft blurred |
| 7 | Clip (5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_07_reject1.mp4 | Rejected after review: mouth stayed closed during dialogue |
| 3 | Clip (6s) | Grok Imagine Video (720p) | - | 0 | shots/shot_03.mp4 | Good (v2). Intense push-in on Krag with natural speaking mouth/jaw movement beneath mustache |
| 4 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_04.mp4 | Good (v2). Captain speaks calmly with natural lip movement, then finishes with a slight closed smirk |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05.mp4 | Good (v2). Captain executes a clean athletic dive roll left toward the winch as Krag's anchor smashes the planks behind him |
| 6 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_06.mp4 | Good (v2). Crisp cutlass-on-shaft spark clash; Krag's clawed left gauntlet stays intact throughout |
| 7 | Clip (5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_07.mp4 | Good (v2). Krag laughs and speaks menacingly with natural mouth movement as his clawed gauntlet clenches into a fist |

| 4 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_04_reject2.mp4 | Rejected after review: Vane's mouth stayed closed through the dialogue close-up |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject2.mp4 | Rejected after review: Vane dropped onto his bottom and rolled backward instead of a forward dive roll from standing |
| 4 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_04.mp4 | Good (v3). Close-up: lips part, jaw drops through several syllables with teeth visible, then closes into a cool smirk. Headband tails move. No text |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject3.mp4 | Rejected: Vane left standing with an aerial flip rather than a shoulder dive roll, and a second anchor appeared |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject4.mp4 | Rejected: still an aerial flip, not a forward shoulder dive roll from standing |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05.mp4 | Used (v5, guided by a mid-dive keyframe). Vane launches from standing and dives forward-left over the winch, then tumbles down and finishes in a low crouch on the left as the anchor smashes the deck. Not a backward roll. The tumble goes head-down over the winch rather than a clean shoulder roll along the planks |

### 25 December, after the owner said Vane's dive roll doesn't look natural and his open mouth doesn't look good

The takes the owner saw were already kept as `shot_04_reject3.mp4` and `shot_05_reject5.mp4` (identical copies of the then-current clips), so they were not copied again.

| 4 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_04.mp4 | Used (v4). Prompted to speak "First time for everything." aloud so the lip-sync follows the speech. Mouth closed until about 0.6 s, then opens, narrows and opens again syllable by syllable until about 1.9 s, then closes into a small smirk for the rest. Never held frozen open |
| 4 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_04_reject4.mp4 | Not used: also natural talking, but the mouth opens wider and stays open longer; kept as the alternate take |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05.mp4 | Used (v6), from the original shot_05.png with no end frame. One anchor only. Krag chops it into the deck at about 1.0 s; Vane drops from standing, curls and rolls low along the planks to the left (about 1.3-1.8 s), then comes up into a low kneel on the far left with his cutlass. The dodge starts just after the impact |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject6.mp4 | Not used: Vane stays standing through the slam and only ducks into a crouch late, with no roll |

Rebuilt: 34.5 s, 10.59 MB, -13.89 LUFS, -1.27 dB peak. Ready for Unity. Not copied to CodyDesktop.

### 25 December, after the owner said Vane's dive roll happens only after Krag's attack and Krag's mouth should move in his first dialogue clip

Only shots 2 and 5 were changed. Shots 1, 3, 4, 6, 7 and 8 are unchanged (checksums verified). Nothing was copied to CodyDesktop.

| 2 | Clip (6s) | Grok Imagine Video (720p) | - | 0 | shots/shot_02_reject1.mp4 | Previous take the owner saw: Krag's mouth stays closed |
| 2 | Clip (6s) | Grok Imagine Video (720p) | - | 0 | shots/shot_02.mp4 | Used. Prompted to speak his line aloud (native speech, clip audio muted in the build). Mouth closed at the start, opens with teeth showing from about 0.75 s, opens and narrows through the line until about 3.3 s, then closed for the rest. Crane hook stays solid, eyepatch stays on the viewer's left, anchor stays upright |
| 2 | Clip (6s) | Grok Imagine Video (720p) | - | 0 | shots/shot_02_reject2.mp4 | Not used: mouth barely opens under the mustache, and the hanging hook changes shape |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject7.mp4 | Previous take the owner saw (v6): dodge starts after the slam |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject8.mp4 | Not used: framing jumps to a closer view mid-clip, Vane still standing as the swing starts |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject9.mp4 | Not used (first new take A): framing jumps mid-clip |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05.mp4 | Used. Framing holds and there is one anchor. Vane starts dropping at about 0.6 s while the anchor is still raised, and is low on the left by about 0.85 s while the anchor is swinging down. The anchor hits the deck at about 0.9-1.0 s, after Vane is already down and clear. Vane stays visible in a low crouch on the left to the end. The dodge is a fast drop into a low crouch/duck sliding left, not a full shoulder roll. After the hit the anchor ends lying on the deck and Krag straightens up rather than staying hunched over it |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject10.mp4 | Not used: early duck, but Vane disappears off the left and Krag lifts the anchor again |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject11.mp4 | Not used: Vane still standing at 0.9 s, framing changes after the hit |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject12.mp4 | Not used: anchor lands at about 0.5 s while Vane is still standing |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject13.mp4 | Not used: Vane vanishes early, framing changes |
| 5 | Clip (3s) | Grok Imagine Video (720p) | - | 0 | shots/shot_05_reject14.mp4 | Not used: anchor swings repeatedly, Vane vanishes |

Rebuilt: 34.5 s, 10.56 MB, -13.89 LUFS, -1.27 dB peak. Ready for Unity. Not copied to CodyDesktop.

### 25 December, after the owner said that in the crossed-blades clip Vane should perform a combo sword strike and Krag should block it

Only shot 6 was changed. Shots 1, 2, 3, 4, 5, 7 and 8 are unchanged (checksums verified). Nothing was copied to CodyDesktop.

| 6 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_06_reject2.mp4 | Previous take the owner saw: blades stay crossed and grind, no combo |
| 6 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_06_reject3.mp4 | Not used (new take A): no clear multi-strike combo |
| 6 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_06_reject4.mp4 | Not used (new take B): no clear multi-strike combo |
| 6 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_06.mp4 | Used (new take C). Opens on the crossed blades. Vane breaks away and lands a high diagonal slash that Krag blocks on the anchor shaft with sparks (about 0.8 s). Vane spins and sweeps a low reverse slash that Krag catches low on the shaft with sparks (about 2.0-2.5 s). Vane then brings a third overhead slash down, which Krag blocks with the raised shaft and a bright burst of sparks (about 3.2 s), and they end locked blade to shaft. Krag's clawed left gauntlet stays intact, the eyepatch stays on the viewer's left, both mouths stay closed, one anchor only. On the low slash the cutlass dips partly below the bottom edge of the frame |
| 6 | Clip (4s -> 3.5s) | Grok Imagine Video (720p) | - | 0 | shots/shot_06_reject5.mp4 | Not used (new take D): Krag's anchor breaks into a short stub mid-clip and Vane's sword leaves his hand for a moment |

Rebuilt: 34.5 s, 10.57 MB, -13.89 LUFS, -1.27 dB peak. Ready for Unity. Not copied to CodyDesktop.
