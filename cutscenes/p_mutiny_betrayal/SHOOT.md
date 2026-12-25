# Shoot sheet: The Mutiny: Betrayal

Written by `python3 tools/ready.py p_mutiny_betrayal` on 2026-12-24. Don't edit it by hand: change `cutscene.json` and run that again.

- **Movie:** 8 shots, 38.75 seconds
- **Left to make:** 19 paid jobs, 58.5 credits for one take each. Allow about 79 with retakes
- **Storyboard:** approved 2026-12-23

## Before you start

1. Run `python3 tools/ready.py p_mutiny_betrayal` again. It catches script lines, prices and files that changed while this waited.
2. Run `higgsfield workspace status` for the balance, and only start a batch it covers.
3. Show the user the batch below, with its price, and wait for a yes. One yes covers one batch, one take each. Ask again for retakes.
4. Run every command from the project folder.

For each job: run the command, download the result to the file named, open it, and go through its checks. Rename a rejected take, such as `shot_02_reject1.png`. Never delete one. Log every job in `brief.md`, good or bad.

## Batch 1: Look test (4.5 credits)

Find out whether the sunset look, both men's faces and the four-person deck work, for the price of three pictures.

### Shot 3, the toast: first frame (1.5 credits)

Save as `cutscenes/p_mutiny_betrayal/stills/shot_03.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium shot of a pirate captain from slightly below, waist up, standing beside his ship'"'"'s wheel. He keeps the same face, grey hair, full grey beard and scar over one eye, a crimson tricorne with a white plume, and a weathered crimson coat with gold trim over an open cream shirt. He holds one pewter tankard of ale at shoulder height in the hand at the left. His other hand is out of frame. He looks proud, with the faintest smirk, mouth closed, no teeth. A lantern and a rope behind him. Low peach-gold sunset light from the left, a pink sea of clouds behind. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/p_mutiny_betrayal/board/shot_03_start.png --wait --wait-timeout 20m
```

- [ ] One tankard, one visible hand
- [ ] Mouth closed. His portrait shows teeth, so the first try may too
- [ ] The wheel is at the right and he is left of centre

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 5, the betrayal: first frame (1.5 credits)

Save as `cutscenes/p_mutiny_betrayal/stills/shot_05.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium shot, waist up, of a man standing in thick black smoke at the right. He keeps the same face, black tricorne with gold trim, one pair of dark round goggles over his eyes, brown hair, green coat with gold embroidery and white lace cravat. His face is clear of the smoke, grim, mouth closed. His one visible arm is stretched out towards the left, and his brown-gloved hand, black with gunpowder, holds a small flintlock pistol level, aimed at something out of frame at the left. Smoke hides his elbow and swirls round the pistol. Dark smoke fills the left half and the edges of the picture. Orange firelight from the lower right glints in his goggles and small flames burn behind him. A little peach sunset shows through the gaps. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/p_mutiny_betrayal/board/shot_05_start.png --wait --wait-timeout 20m
```

- [ ] One arm, one hand, one pistol, pointing left. It is a pistol, not a musket
- [ ] Goggles over his eyes only, with no second pair on the hat
- [ ] Dark overall, with the glow at the right, to match the end of shot 4
- [ ] His face is clear of the smoke, because the video model only knows what it sees here

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 1, toast wide: first frame (1.5 credits)

Save as `cutscenes/p_mutiny_betrayal/stills/shot_01.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. The deck of a wooden pirate airship at sunset, seen at eye level. Exactly four people, each holding one pewter tankard of ale. Draw their bodies properly, with natural adult proportions, from boots to hat, and keep the outfits shown. At the left, an old sailor keeps the same face, white moustache, blue brimmed storm hat tied under his chin and cream cable-knit sweater, with a knee-length navy greatcoat open over it, grey trousers and dark brown boots. Next to him, a tall, broad-shouldered man. We see only his back: he is turned away from us, towards the captain, and his face is hidden. Never turn him around. From behind we see shaggy dark brown hair, the knot and tails of a red headband, the back of a dark navy coat-shirt with sleeves rolled to the elbow, one brown leather strap running diagonally across his back, a wide brown belt with pouches, metal clips and a coil of rope, brown fingerless gloves, dark trousers and brown knee boots with folded cuffs. In the middle, on the raised deck beside the ship'"'"'s wheel, the captain keeps the same face, grey hair, full grey beard and scar over one eye, a crimson tricorne with a white plume, and a weathered knee-length crimson coat with gold trim over an open cream shirt, a wide brown belt, black trousers and black boots. At the right, a young woman keeps the same face, wild red curls, brass goggles on her forehead, freckles, cream shirt, brown leather vest, a brown belt with a powder horn, grey trousers and dark buckled boots, and holds her tankard high. They look glad and tired, mouths closed. A closed square wooden hatch lies in the planks at the right. A crimson pennant streams from the rigging. Low peach-gold sunset light from the left, a pink sea of clouds behind. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/p_mutiny_betrayal/board/shot_01_start.png --wait --wait-timeout 20m
```

- [ ] Exactly four people and one tankard each, no doubled hats or arms
- [ ] The First Mate has his back to us and matches the left-hand figure in `bible/characters/CaptainHeist.png`: tall and broad-shouldered, shaggy dark hair, navy coat-shirt, one strap, pouch belt with rope, cuffed boots. The Krag shoot's first try turned him round, so look for this first
- [ ] The closed hatch is clear to see at the right, above y=568 (the dialogue box covers everything below)
- [ ] Cassian's plume, scar and crimson coat match his portrait
- [ ] Below the chest, outfits match bible/models/: Tobin's open navy greatcoat, Cassian's knee-length coat and black boots, Mirren's grey trousers and belt

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Show the user all three. Go on only if Cassian and Morrow match their portraits and the style matches the heist. If the deck fails twice, fix its panel in `board/draw.py` before paying for a third try.

## Batch 2: The other stills (12 credits)

Finish every first and last frame. Shot 4 is an edit of shot 1's picture, so shot 1 must be approved first.

### Shot 6, ten years: first frame (1.5 credits)

Save as `cutscenes/p_mutiny_betrayal/stills/shot_06.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Close-up of a pirate captain at the left, looking to the right of the frame. He keeps the same face, grey hair, full grey beard and scar over one eye, a crimson tricorne with a white plume, and a weathered crimson coat with gold trim over an open cream shirt. His face is hard and hurt, mouth closed in a tight line, no smile, no teeth. The ship'"'"'s wheel is softly out of focus at the right, with black smoke drifting across the sky behind it. Low peach-gold sunset light from the left, and orange firelight on his right-hand cheek. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/p_mutiny_betrayal/board/shot_06_start.png --wait --wait-timeout 20m
```

- [ ] He looks RIGHT. If not, flip the still before animating. Check that the scar is still over the same eye
- [ ] No smile and no teeth
- [ ] Same man as shot 3

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 4, the blast: first frame (1.5 credits)

Save as `cutscenes/p_mutiny_betrayal/stills/shot_04.png`. Needs `shot_01.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. It is one moment later: the square hatch at the right has just been blown open from below. A bright orange fireball and broken planks burst up out of it, with black smoke rising above. Orange firelight falls on everyone from the right. The old sailor at the left and the man in the red headband are thrown back a step. The man in the red headband still has his back to us, his face hidden, with one arm up against the blast. The captain at the wheel stands firm and steady, one hand on the wheel. The young woman at the right is hidden behind the fireball. Three pewter tankards hang in mid-air. The crimson pennant hangs limp. Keep the deck, the camera, the faces, the costumes, the sunset sky and the drawing style exactly as they are. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/p_mutiny_betrayal/stills/shot_01.png --wait --wait-timeout 20m
```

- [ ] Same deck and same framing as shot 1, so the flash hides the join
- [ ] The First Mate still has his back to us, in the same clothes as shot 1
- [ ] Cassian is steady while the others are thrown back
- [ ] Mirren is gone behind the fire, not half melted into it

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 4, the blast: last frame (1.5 credits)

Save as `cutscenes/p_mutiny_betrayal/stills/shot_04_end.png`. Needs `shot_04.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. A few seconds later, thick black smoke has rolled in from the right and covers almost the whole picture. Only faint shapes of the rail and the mast show at the far left edge. A dim orange glow burns through the smoke just right of the centre. No people can be seen. The picture is very dark. Keep the drawing style exactly as it is. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/p_mutiny_betrayal/stills/shot_04.png --wait --wait-timeout 20m
```

- [ ] Dark almost to the edges, with the glow right of centre at about x=830, y=400. Pale smoke would show the join

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 7, lift-core burning: first frame (1.5 credits)

Save as `cutscenes/p_mutiny_betrayal/stills/shot_07.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. The engine room below the deck of a wooden airship: dark teal walls and brass pipes. At the left, an iron door with a steel wrench jammed through its wheel. Left of centre stands an older woman, seen from the waist up. She keeps the same face, dark skin, grey hair pinned up, brass goggles on her forehead, oil-stained work overalls and coiled rope on her shoulder. She holds up one lit lantern. Her face is alarmed, mouth closed. At the right, a giant glowing cyan crystal, taller than she is, stands in a round brass ring, with a few white cracks in it and orange fire licking round its base. Cyan light from the right, orange light from below. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/p_mutiny_betrayal/board/shot_07_start.png --wait --wait-timeout 20m
```

- [ ] The wrench through the door's wheel is easy to see. It is how Morrow jammed the hatch
- [ ] One lantern, one raised arm
- [ ] The crystal is whole and cyan

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 7, lift-core burning: last frame (1.5 credits)

Save as `cutscenes/p_mutiny_betrayal/stills/shot_07_end.png`. Needs `shot_07.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. The crystal has just exploded. A huge orange and white fireball, centred a little right of the middle, fills almost the whole picture, with small sharp cyan shards flying out at its edges. The woman, the door and the room can no longer be seen. Keep the drawing style exactly as it is. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/p_mutiny_betrayal/stills/shot_07.png --wait --wait-timeout 20m
```

- [ ] The fireball's centre is right of the middle, at about x=800, y=380, where shot 8's fireball starts
- [ ] No person left in it

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 8, the armada: first frame (1.5 credits)

Save as `cutscenes/p_mutiny_betrayal/stills/shot_08.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. High above a pink sea of clouds at sunset. Right of centre, a large pirate airship: red and white striped balloons over a dark wooden hull with gold bands. Its nose is just starting to dip, and a large orange fireball bursts from its middle. At the upper left, two enemy warships push their noses out of a tall bank of cream clouds. Each has two white and blue balloons side by side over a blue and gold hull. Exactly three ships. Low peach-gold sunset light from the left. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/p_mutiny_betrayal/board/shot_08_start.png --wait --wait-timeout 20m
```

- [ ] Exactly three ships, and the fireball at about x=800, y=380, where shot 7 ended
- [ ] Warships blue and white, pirate ship red and white. No mixed colours

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 8, the armada: last frame (1.5 credits)

Save as `cutscenes/p_mutiny_betrayal/stills/shot_08_end.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. High above a pink sea of clouds at sunset, seen from further back. Right of centre and low, a small pirate airship with red and white striped balloons and a dark wooden hull tips nose-down, burning, with a tall column of black smoke rising straight up from it. At the upper left, two enemy warships hang in front of a tall bank of cream clouds, higher than the pirate ship. Each has two white and blue balloons side by side over a blue and gold hull. Exactly three ships. Low peach-gold sunset light from the left. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/p_mutiny_betrayal/board/shot_08_end.png --wait --wait-timeout 20m
```

- [ ] The same three ships and the same sky as the first frame
- [ ] Nothing important in the bottom right corner (Skip button) or below y=568 (dialogue box)

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 2, wind dies: first frame (1.5 credits)

Save as `cutscenes/p_mutiny_betrayal/stills/shot_02.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Close-up of an old sailor at the left. He keeps the same face, white moustache, blue brimmed storm hat tied under his chin and cream cable-knit sweater, with a navy greatcoat open over it. His mouth is closed, a trace of a smile left in his eyes. Behind him, softly out of focus, a large cream sail hangs slack in folds and a crimson pennant hangs straight down, dead still. Low peach-gold sunset light from the left, a pink sea of clouds behind. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/p_mutiny_betrayal/board/shot_02_start.png --wait --wait-timeout 20m
```

- [ ] The pennant hangs straight down
- [ ] He is on the left, with empty space at the right
- [ ] The navy greatcoat is open over the sweater, as in shot 1

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Run `python3 tools/cutscene.py build p_mutiny_betrayal --animatic`. It now cuts the real stills together. Show the user, and settle every join here, where a fix costs 1.5 credits and not 5.

## Batch 3: The betrayal (14 credits)

The three clips that carry the scene: the reveal, Cassian's face and the blast.

### Shot 5, the betrayal: clip (7 credits)

Save as `cutscenes/p_mutiny_betrayal/shots/shot_05.mp4`. Needs `shot_05.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 7 --prompt 'The black smoke rolls away to the left and thins, slowly uncovering the outstretched arm and the pistol, then the deck rail and the sunset behind him. The man holds completely still with the pistol level. He swallows once. The pistol trembles very slightly. Firelight flickers in his goggles. His mouth stays closed. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/p_mutiny_betrayal/stills/shot_05.png --wait --wait-timeout 20m
```

- [ ] The pistol never points anywhere but left, and never fires
- [ ] No second hand reaches for it
- [ ] By about 2 seconds his face and the pistol are both easy to read

**If takes keep failing, or credits run out:** For 1.5 credits: make a second still with the smoke gone, then slide hand-cut smoke layers off to the left between the two. He only has to stand still.

### Shot 6, ten years: clip (4 credits)

Save as `cutscenes/p_mutiny_betrayal/shots/shot_06.mp4`. Needs `shot_06.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'The captain stares to the right and does not blink. His jaw sets. Then the ship jolts once, orange firelight flares on his cheek, and his eyes drop to the deck below. His mouth stays closed. Thin smoke drifts to the left behind him. Very slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/p_mutiny_betrayal/stills/shot_06.png --wait --wait-timeout 20m
```

- [ ] His eyes drop only near the end, after 3 seconds
- [ ] The scar and the plume hold their shape

**If takes keep failing, or credits run out:** For 1.5 credits: `camera` tier with `"zoom": [1, 1.08]` and `"turn": [3.1, 0.3]`, blending to an `end_still` with his eyes lowered.

### Shot 4, the blast: clip (3 credits)

Save as `cutscenes/p_mutiny_betrayal/shots/shot_04.mp4`. Needs `shot_04.png`, `shot_04_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'The blast throws planks up and out. The old sailor and the man in the red headband stagger back and the tankards fall. The captain does not flinch and keeps his hand on the wheel. Thick black smoke rolls in from the right to the left until it covers the whole frame. One hard jolt, then the camera is locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/p_mutiny_betrayal/stills/shot_04.png --end-image cutscenes/p_mutiny_betrayal/stills/shot_04_end.png --wait --wait-timeout 20m
```

- [ ] Smoke travels right to left
- [ ] People are covered by the smoke, not dissolved

**If takes keep failing, or credits run out:** Free: hold the still with a camera shake and slide hand-made smoke over it, ending on `stills/shot_04_end.png`. At 2.5 seconds behind a white flash, that reads well.

**Stop here.** If these hold up, the rest is safe to buy. If faces drift, stop and rethink the model before spending more.

## Batch 4: The rest (28 credits)

In order of need. If credits run out partway, use the free version named under each shot that is left.

### Shot 3, the toast: clip (4 credits)

Save as `cutscenes/p_mutiny_betrayal/shots/shot_03.mp4`. Needs `shot_03.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'The captain raises the tankard in one smooth, slow move until it is high above his hat, and holds it there. Once, his eyes flick to the right of the frame and back. His mouth stays closed. Very slow push in from below. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/p_mutiny_betrayal/stills/shot_03.png --wait --wait-timeout 20m
```

- [ ] The tankard ends at its highest point and stays in frame
- [ ] No second hand appears on the tankard
- [ ] The glance goes right, towards the hatch. It is a clue that he planned this. Keep the take without it if the rest is good

**If takes keep failing, or credits run out:** Cut the arm and tankard out of the still and raise them by hand, the way `p_heist_intro/shots/shot_07_parts/` moves the musket.

### Shot 7, lift-core burning: clip (5 credits)

Save as `cutscenes/p_mutiny_betrayal/shots/shot_07.mp4`. Needs `shot_07.png`, `shot_07_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'The woman holds the lantern up and turns her face from the crystal up towards the deck above. The room shakes. White cracks race across the glowing crystal. Then it bursts into an orange fireball that swells from the right until it fills the whole frame. Slight handheld shake. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/p_mutiny_betrayal/stills/shot_07.png --end-image cutscenes/p_mutiny_betrayal/stills/shot_07_end.png --wait --wait-timeout 20m
```

- [ ] The crystal keeps its shape until it bursts, in the last second
- [ ] The fire covers her. She never burns or melts on screen. Trim the clip if she does

**If takes keep failing, or credits run out:** Use the good part of the clip up to the first cracks, then cut to the last-frame still with a hand-made flash and shake.

### Shot 1, toast wide: clip (5 credits)

Save as `cutscenes/p_mutiny_betrayal/shots/shot_01.mp4`. Needs `shot_01.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'The young woman pushes her tankard higher and ale slops over the rim. The old sailor and the captain raise theirs in answer. The man in the red headband stays with his back to us. The crimson pennant snaps in the wind, then sinks limp in the last second. The hatch at the right stays shut. Slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/p_mutiny_betrayal/stills/shot_01.png --wait --wait-timeout 20m
```

- [ ] The hatch stays shut and nobody turns into someone else
- [ ] Tankards stay in the hands that hold them
- [ ] Mouths stay closed and no wide grins

**If takes keep failing, or credits run out:** Free: change `tier` to `camera` with `"camera": {"zoom": [1, 1.07]}`. The push-in over the still carries the shot, as in the heist's shot 1. If the First Mate faces us: free, put `board/art/HeroBack.png` over him, the way `a1_krag_dead_weight/stills/repair.py` does in `shot_02_back`.

### Shot 2, wind dies: clip (5 credits)

Save as `cutscenes/p_mutiny_betrayal/shots/shot_02.mp4`. Needs `shot_02.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'The warmth fades from the old sailor'"'"'s face. His eyes climb slowly to the slack sail, hold there, then slide to the right of the frame. His head barely moves. The sail and the pennant hang completely still. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/p_mutiny_betrayal/stills/shot_02.png --wait --wait-timeout 20m
```

- [ ] His eyes end looking RIGHT. If they go left, the cut to Cassian reads backwards: reject it
- [ ] The pennant and the sail never move
- [ ] His mouth stays closed under the moustache

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.04]`. Shift the pupils by hand between two copies of the still and use the second as `end_still`.

### Shot 8, the armada: clip (9 credits)

Save as `cutscenes/p_mutiny_betrayal/shots/shot_08.mp4`. Needs `shot_08.png`, `shot_08_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 9 --prompt 'Slow pull back. The fireball on the striped airship rolls up into a tall column of black smoke, and the airship tips nose-down and sinks slowly. The two blue and white warships glide out of the cloud bank at the upper left, side by side, towards it. The clouds barely move. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/p_mutiny_betrayal/stills/shot_08.png --end-image cutscenes/p_mutiny_betrayal/stills/shot_08_end.png --wait --wait-timeout 20m
```

- [ ] No extra ships appear and no balloons split or merge
- [ ] The smoke rises straight up, because the wind has died

**If takes keep failing, or credits run out:** Free: cut the ships out of the two stills and move them over the sky by hand (scale, sink, drift), with a smoke column on top. This also saves the dearest clip in the movie.

**Stop here.** Build the movie and review it before paying for any retake.

## Finish

1. `python3 tools/cutscene.py build p_mutiny_betrayal`, then look at `out/sheet.png` and `out/joins.png`. Fix every FAIL line.
2. Ask the user to watch it with sound. You can't hear it.
3. Only when the user asks for it in the game, follow step 7 of `CLAUDE.md` and these notes:

   - Phase: mission `p_mutiny`, "The Mutiny". Add `"movie": "p_mutiny_betrayal"` to it in `campaign_content.json`.
   - Remove the first 8 shots from `Assets/Game/Resources/Cutscenes/p_mutiny_the_mutiny.json`, or the betrayal plays twice. They run from Mirren's "Two patrols sunk" to the narrator's "how they'd found us so fast". The scene then opens on "Round them up". Check the lines, not the count, because that file is still being edited.
   - The phase already sets `the_sovereign_descends` as its music, so the in-engine part picks up the same song. Listen for a clumsy restart after the movie's fade.
   - Run `python3 tools/gen_story_docs.py` in the Unity project, then `unity-clone-test --filter CutsceneTests`.
