# Shoot sheet: Dead-Weight: Face to Face with Krag

Written by `python3 tools/ready.py a1_krag_dead_weight` on 2026-12-24. Don't edit it by hand: change `cutscene.json` and run that again.

- **Movie:** 8 shots, 34.5 seconds
- **Left to make:** 12 paid jobs, 37 credits for one take each. Allow about 50 with retakes
- **Storyboard:** approved 2026-12-23

## Before you start

1. Run `python3 tools/ready.py a1_krag_dead_weight` again. It catches script lines, prices and files that changed while this waited.
2. Run `higgsfield workspace status` for the balance, and only start a batch it covers.
3. Show the user the batch below, with its price, and wait for a yes. One yes covers one batch, one take each. Ask again for retakes.
4. Run every command from the project folder.

For each job: run the command, download the result to the file named, open it, and go through its checks. Rename a rejected take, such as `shot_02_reject1.png`. Never delete one. Log every job in `brief.md`, good or bad.

## Batch 1: Look test (done)

Find out whether Krag's face, the size difference and the anchor work, for the price of three pictures.

**Stop here.** Show the user all three. Go on only if Krag matches his portrait, the patch is on the correct eye and the anchor looks like one real object. If shot 5 fails twice, fix its pose in `board/stage.py` before paying for a third try.

## Batch 2: The other stills (9 credits)

Finish every first and last frame. Shot 5's last frame is an edit of its first, so that one must be approved first.

### Shot 5, the anchor falls: last frame (1.5 credits)

Save as `cutscenes/a1_krag_dead_weight/stills/shot_05_end.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Keep this exact picture: the same two men, clothes, deck, winch, rail, crane post, sky and camera. Change only the moment. The big man has brought the anchor down: he is bent forward with both feet planted, and the anchor'"'"'s head is buried in smashed planks in the middle of the deck. Broken splinters and a low burst of dust fly up around it. The other man has jumped back to the left, close to the winch, on his feet in a low crouch, unhurt, cutlass still in his hand. The black patch stays over the big man'"'"'s eye on the left-hand side of his face, and his mouth stays closed. Both men stay exactly the same size. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a1_krag_dead_weight/stills/shot_05.png --wait --wait-timeout 20m
```

- [ ] The anchor's head is in the broken deck between them, and touches nobody
- [ ] The captain is on his feet, further left, unhurt
- [ ] The winch, rail and crane post are where they were in the first frame
- [ ] The patch is on the LEFT side of Krag's face, and the captain is no smaller than in the first frame

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 4, first time for everything: first frame (1.5 credits)

Save as `cutscenes/a1_krag_dead_weight/stills/shot_04.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout and the pose. Close-up of a rugged man in his thirties at the left of the picture, in profile, looking to the right and slightly upwards at someone taller just out of frame. He keeps the same face, strong jaw, stubble, shaggy dark brown hair falling over a red headband tied at the back, a dark navy coat-shirt with wide lapels open over a laced cream shirt, and one brown leather strap across his chest. His mouth is closed, with the faintest trace of a smirk at one corner. Behind him, softly out of focus, a big iron winch wound with pale rope, a rusted rail and the murky olive-green sky with a small pale sun. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a1_krag_dead_weight/board/shot_04_start.png --wait --wait-timeout 20m
```

- [ ] The face and hair match `bible/characters/CaptainHeist.png`
- [ ] He is at the left and looks RIGHT and slightly up
- [ ] Navy coat-shirt with wide lapels, laced cream shirt, one strap, red headband

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 6, steel on iron: first frame (1.5 credits)

Save as `cutscenes/a1_krag_dead_weight/stills/shot_06.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium shot from the side, both men from the knees up, pressed close together. Exactly two people. At the left, a tall, broad-shouldered man in his thirties, a full-grown adult with natural, realistic proportions and a normal-sized head. He keeps the same rugged face with a strong jaw and stubble, shaggy dark brown hair falling over a red headband tied at the back, a long dark navy coat-shirt with wide lapels and sleeves rolled to the elbow, open over a cream shirt, one brown leather strap across his chest, brown fingerless gloves, a wide brown belt with pouches, metal clips and a coil of rope, dark trousers and brown knee boots with folded cuffs. He drives one curved cutlass with a brass hand guard forward and up. At the right, a huge, heavy-set pirate, a head taller than the other man, who keeps the same face, swept-back red hair, long braided red beard with metal rings, and a black eyepatch over the eye on the left of the picture, with spiked dark iron shoulder plates, crossed brown leather straps over a grey-green tunic, bare arms, a clawed iron gauntlet on the hand at the right, a brown leather apron, a wide brown belt, dark trousers and heavy iron-grey boots, blocks with the long leather-wrapped iron shaft of a ship'"'"'s anchor, held upright between them. The blade is locked hard against the shaft and one bright burst of orange sparks flies from where they touch. The other man looks up at the big man. The big man looks down at him. Both mouths are closed. The deck of a scrap-built airship: rusted red-brown plates and dark planks, a low rusted rail, a tall iron crane post. Behind them a murky olive-green sky full of drifting haze, with a small pale sun. A dull orange glow comes from below at the lower right. The black patch covers the big man'"'"'s eye on the left-hand side of his face, the side nearest the other man, even though he faces left. The other man is only about a head shorter than him. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a1_krag_dead_weight/board/shot_06_start.png --wait --wait-timeout 20m
```

- [ ] One cutlass and one anchor shaft, touching at the sparks
- [ ] The captain matches `bible/characters/CaptainHeist.png`: tall and broad-shouldered, normal-sized head, shaggy dark hair, long navy coat-shirt, pouch belt, cuffed boots
- [ ] Hands are whole and hold what they should
- [ ] Both faces match their portraits, with the patch on the LEFT of Krag's face
- [ ] The captain is a tall grown man about a head shorter than Krag, not half his size (shot 5's first take got this wrong)
- [ ] Outfits, anchor and deck match shots 2 and 5
- [ ] The cutlass has a brass hand guard, as in shot 5

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 7, little bird: first frame (1.5 credits)

Save as `cutscenes/a1_krag_dead_weight/stills/shot_07.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium shot, from the thighs up, of a huge, heavy-set pirate who keeps the same face, swept-back red hair, long braided red beard with metal rings, and a black eyepatch over the eye on the left of the picture, with spiked dark iron shoulder plates, crossed brown leather straps over a grey-green tunic, bare arms, a clawed iron gauntlet on the hand at the right, a brown leather apron, a wide brown belt, dark trousers and heavy iron-grey boots. He stands right of centre and his good eye looks to the left, at someone out of frame. In his fist at the left he holds one ship'"'"'s anchor upright on a long leather-wrapped iron shaft. His other arm, with the gauntlet, hangs open at his side. His mouth is closed, and his good eye is amused. The deck of a scrap-built airship: rusted red-brown plates and dark planks, a low rusted rail, a tall iron crane post. Two wooden crates by the rail at the left. Behind them a murky olive-green sky full of drifting haze, with a small pale sun. A dull orange glow comes from below at the lower right. No other people. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a1_krag_dead_weight/board/shot_07_start.png --wait --wait-timeout 20m
```

- [ ] The patch is on the LEFT of the picture and he looks LEFT
- [ ] One anchor in one fist, one gauntlet on the other hand
- [ ] No fresh damage to the armour
- [ ] Outfits, anchor and deck match shots 2 and 5

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 8, a long way down: first frame (1.5 credits)

Save as `cutscenes/a1_krag_dead_weight/stills/shot_08.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Wide shot from high up, both men small in the picture. Exactly two people. At the left, a tall, broad-shouldered man in his thirties, a full-grown adult with natural, realistic proportions and a normal-sized head. He keeps the same rugged face with a strong jaw and stubble, shaggy dark brown hair falling over a red headband tied at the back, a long dark navy coat-shirt with wide lapels and sleeves rolled to the elbow, open over a cream shirt, one brown leather strap across his chest, brown fingerless gloves, a wide brown belt with pouches, metal clips and a coil of rope, dark trousers and brown knee boots with folded cuffs. He stands ready with one curved cutlass with a brass hand guard. Right of centre, facing him, a huge, heavy-set pirate, a head taller than the other man, who keeps the same face, swept-back red hair, long braided red beard with metal rings, and a black eyepatch over the eye on the left of the picture, with spiked dark iron shoulder plates, crossed brown leather straps over a grey-green tunic, bare arms, a clawed iron gauntlet on the hand at the right, a brown leather apron, a wide brown belt, dark trousers and heavy iron-grey boots, holds one ship'"'"'s anchor on a long shaft. Bare deck lies between them. Close behind the big man, at the right, a wide square cargo bay stands open in the deck, edged with worn orange paint, and far below through it dark green cloud turns in a slow whirlpool with a dull orange glow. The deck of a scrap-built airship: rusted red-brown plates and dark planks, a low rusted rail, a tall iron crane post. At the far left, an iron winch wound with pale rope. Behind them a murky olive-green sky full of drifting haze, with a small pale sun. The black patch covers the big man'"'"'s eye on the left-hand side of his face, the side nearest the other man, even though he faces left. The other man is only about a head shorter than him. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a1_krag_dead_weight/board/shot_08_start.png --wait --wait-timeout 20m
```

- [ ] Exactly two people, the captain left, Krag right, both easy to tell apart at this size
- [ ] The captain matches `bible/characters/CaptainHeist.png`: tall and broad-shouldered, normal-sized head, shaggy dark hair, long navy coat-shirt, pouch belt, cuffed boots
- [ ] The open bay is behind Krag and clearly a drop, not a carpet or a table
- [ ] The bay is mostly above y=568
- [ ] The captain's whole body is inside the picture, away from the left edge
- [ ] The captain is a tall grown man about a head shorter than Krag, not half his size (shot 5's first take got this wrong)
- [ ] The patch is on the LEFT side of Krag's face
- [ ] Outfits, anchor and deck match shots 2 and 5
- [ ] The cutlass has a brass hand guard, as in shot 5

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 1, the Iron Maw: first frame (1.5 credits)

Save as `cutscenes/a1_krag_dead_weight/stills/shot_01.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. A huge scrap-built pirate airship, seen from the side, hangs in thick olive-green haze. Its balloon is a patchwork of rust-red and dirty cream panels with dark iron ribs. Its barge-like hull has two prows, both bristling with iron spikes, like an open jaw. One heavy, taut iron chain runs from between the prows down to the lower right and out of the picture. Thin dark battle smoke trails from the balloon to the upper left. Far below, the green cloud turns in a slow, wide whirlpool. No other ship and no people in the picture. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a1_krag_dead_weight/board/shot_01_start.png --wait --wait-timeout 20m
```

- [ ] One ship only. The player's ship changes from player to player, so it must not appear
- [ ] Patchwork rust and cream balloon and a spiked double prow, like the game's Iron Maw
- [ ] One chain, taut, leaving at the lower right
- [ ] No lettering or flags with symbols

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Run `python3 tools/cutscene.py build a1_krag_dead_weight --animatic`. It now cuts the real stills together, and shots 1 and 8 are finished. Show the user, and settle every join here, where a fix costs 1.5 credits.

## Batch 3: The meeting and the slam (15 credits)

The clips that carry the scene: Krag's face, the anchor coming down, and the first sight of him.

### Shot 3, Krag: clip (6 credits)

Save as `cutscenes/a1_krag_dead_weight/shots/shot_03.mp4`.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 6 --prompt 'He holds the stare to the left. His eye narrows slowly. His chest rises and falls with one heavy breath and the rings in his beard shift. The haze drifts behind him. Very slow push in. His mouth stays closed. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a1_krag_dead_weight/stills/shot_03.png --wait --wait-timeout 20m
```

- [ ] The patch never moves or turns into an eye
- [ ] His mouth stays closed, with no teeth
- [ ] The beard rings and shoulder spikes keep their number and shape

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.1]`. A still stare suits him.

### Shot 5, the anchor falls: clip (3 credits)

Save as `cutscenes/a1_krag_dead_weight/shots/shot_05.mp4`. Needs `shot_05_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'The big man brings the anchor down in one huge swing to the left. The captain springs back to the left, clear of it. The anchor'"'"'s head smashes into the deck between them and planks burst upwards in splinters and dust. The camera jolts once on the impact, then holds still. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a1_krag_dead_weight/stills/shot_05.png --end-image cutscenes/a1_krag_dead_weight/stills/shot_05_end.png --wait --wait-timeout 20m
```

- [ ] One swing, one impact, and nobody passes through anything
- [ ] Note when the anchor lands. The slam sound expects it 1.5 seconds in. Set `trim_start`, or move the cues

**If takes keep failing, or credits run out:** About free: use both stills with the `camera` tier and `"camera": {"zoom": [1, 1.05], "turn": [1.45, 0.06]}`. It snaps from raised to landed on the slam sound, like a comic.

### Shot 2, he was waiting: clip (6 credits)

Save as `cutscenes/a1_krag_dead_weight/shots/shot_02.mp4`.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 6 --prompt 'The camera drifts slowly forward past the captain'"'"'s shoulder towards the big man. The big man stands planted and lets his head tilt slightly to one side, sizing him up. The anchor stays upright in his fist. The captain does not move. The crane hook sways a little. Haze drifts behind them. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a1_krag_dead_weight/stills/shot_02.png --wait --wait-timeout 20m
```

- [ ] The captain never turns round
- [ ] The anchor keeps its shape and stays in the same hand
- [ ] Krag's mouth stays closed under the beard

**If takes keep failing, or credits run out:** Free: change `tier` to `camera` with `"camera": {"zoom": [1, 1.1]}`. The drift forward carries the shot.

**Stop here.** If Krag's face and the anchor hold up, the rest is safe to buy. If they drift, stop and rethink before spending more.

## Batch 4: The rest (13 credits)

In order of need. If credits run out partway, use the free version named under each shot that is left.

### Shot 6, steel on iron: clip (4 credits)

Save as `cutscenes/a1_krag_dead_weight/shots/shot_06.mp4`. Needs `shot_06.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'They strain against each other, blade against shaft, sparks spitting where the metal grinds. The captain leans in and shoves. The blade scrapes along the shaft towards the big man'"'"'s iron shoulder plate with a brighter burst of sparks, and the big man is forced half a step back to the right. Slight handheld shake. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a1_krag_dead_weight/stills/shot_06.png --wait --wait-timeout 20m
```

- [ ] No blood and no broken armour. Krag looks unhurt when the fight starts
- [ ] Krag is the one who gives ground
- [ ] The blade never bends or passes through the shaft or anyone

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1.02, 1.12]`. The still holds the clash, and the sound does the rest.

### Shot 7, little bird: clip (5 credits)

Save as `cutscenes/a1_krag_dead_weight/shots/shot_07.mp4`. Needs `shot_07.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'He gives one short, amused snort through his nose and his shoulders jolt once. Then the amusement drains away and his stare to the left goes cold. The clawed gauntlet closes slowly into a fist. The anchor stays upright. Slow push in. His mouth stays closed. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a1_krag_dead_weight/stills/shot_07.png --wait --wait-timeout 20m
```

- [ ] His mouth stays closed. If he laughs with teeth, reject it
- [ ] The gauntlet keeps its shape as it closes
- [ ] He ends colder than he began

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.07]`. The line carries the change of mood.

### Shot 4, first time for everything: clip (4 credits)

Save as `cutscenes/a1_krag_dead_weight/shots/shot_04.mp4`. Needs `shot_04.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'He keeps his eyes up and to the right. One eyebrow lifts slightly and the corner of his closed mouth tightens into a small smirk. The ends of the headband stir in the wind. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a1_krag_dead_weight/stills/shot_04.png --wait --wait-timeout 20m
```

- [ ] The smirk stays small, with no teeth and no grin
- [ ] His eyes never leave the right side

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.05]`. The smirk is already in the still.

**Stop here.** Build the movie and review it before paying for any retake.

## Finish

1. `python3 tools/cutscene.py build a1_krag_dead_weight`, then look at `out/sheet.png` and `out/joins.png`. Fix every FAIL line.
2. Ask the user to watch it with sound. You can't hear it.
3. Only when the user asks for it in the game, follow step 7 of `CLAUDE.md` and these notes:

   - Phase: mission `a1_krag`, "Dead-Weight". Add `"movie": "a1_krag_dead_weight"` to it in `campaign_content.json`.
   - The movie replaces the whole scene, and all four spoken lines are in it. After a movie the game still plays the phase's in-engine scene and `lines` (`CampaignScreens.ContinueAfterMovie`), so remove `"cutscene": "a1_krag_dead_weight"` and set `"lines": []`, or the meeting plays twice.
   - Move `Resources/Cutscenes/a1_krag_dead_weight.json` out of `Resources`, because `CutsceneTests` fail on a scene file no phase plays. Ask the user where to keep it. Don't delete it.
   - `script.md` is written from those lines, so they will drop out of it. Ask the user whether `gen_story_docs.py` should learn to print movie lines first.
   - Keep `"boardOnly": true`. The scene only happens if the player captured the Iron Maw.
   - The movie always shows the captain's default outfit, even if the player has bought another style.
   - The boss fight after it plays `leviathan_of_the_upper_winds`, and so does the end of the movie. Listen for a clumsy restart after the fade.
   - Run `python3 tools/gen_story_docs.py` in the Unity project, then `unity-clone-test --filter CutsceneTests`.
