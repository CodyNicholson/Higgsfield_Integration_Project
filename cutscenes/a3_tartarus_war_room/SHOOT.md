# Shoot sheet: The War Room: Cassian Lives

Written by `python3 tools/ready.py a3_tartarus_war_room` on 2026-12-24. Don't edit it by hand: change `cutscene.json` and run that again.

- **Movie:** 11 shots, 73 seconds
- **Left to make:** 21 paid jobs, 72.5 credits for one take each. Allow about 98 with retakes
- **Storyboard:** approved 2026-12-23

## Before you start

1. Run `python3 tools/ready.py a3_tartarus_war_room` again. It catches script lines, prices and files that changed while this waited.
2. Run `higgsfield workspace status` for the balance, and only start a batch it covers.
3. Show the user the batch below, with its price, and wait for a yes. One yes covers one batch, one take each. Ask again for retakes.
4. Run every command from the project folder.

For each job: run the command, download the result to the file named, open it, and go through its checks. Rename a rejected take, such as `shot_02_reject1.png`. Never delete one. Log every job in `brief.md`, good or bad.

## Batch 1: Look test (4.5 credits)

Find out whether Cassian the Admiral, the captain facing left, and the chained crew all look right, for the price of three pictures.

### Shot 2, the chair turns: last frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_02_end.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium shot of a man about sixty sitting in a tall crimson leather chair with a gold top rail, behind a map table. He keeps the same face: slicked-back grey hair, short grey goatee, pale blue eyes, and one thin scar running down over the eye on the left of the picture. He wears the same white and blue admiral'"'"'s coat with a high gold-trimmed blue collar, a polished gold neck plate, thick gold rope epaulettes and medals, and a deep crimson cape behind his shoulders. No hat. His shoulders and coat run naturally down behind the table. He looks to the right, at someone just out of frame, calm and faintly bored, mouth closed. An old crimson pirate tricorne with a white plume lies on the table at the left. A gold goblet stands on the table at the right. Tall amber glass panes glow behind him. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/board/shot_02_end.png --wait --wait-timeout 20m
```

- [ ] The face matches the CassianAdmiral portrait, with the scar over the eye on the LEFT of the picture
- [ ] No hat on his head, and one tricorne on the table
- [ ] White and blue coat, gold epaulettes, gold neck plate

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 3, they told me: first frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_03.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium close-up of a man of about thirty at the right of the picture, turned to the left. He keeps the same face, stubble, shaggy dark brown hair and red headband knotted behind his head at the right, a dark navy coat with an open collar, a cream shirt and one brown leather strap across his chest. Finish his shoulders and coat so they run naturally out of the bottom of the picture. His eyes are fixed on someone out of frame at the left. His mouth is closed. Behind him, softly out of focus, a dark crimson padded wall and a gold banner. Cool blue light on him, with one edge of warm gold from the left. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/board/shot_03_start.png --wait --wait-timeout 20m
```

- [ ] The face matches `bible/characters/CaptainHeist.png`
- [ ] He faces LEFT, with the headband knot at the right
- [ ] Mouth closed, no teeth
- [ ] His strap runs down from the shoulder at the left. If it swapped sides, he has been mirrored

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 7, her hold: first frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_07.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Inside the dark timber hold of an airship. In the middle a tall glowing cyan crystal stands in a round brass ring, the only light in the room. Exactly three prisoners stand around it, seen from the waist up, each with one iron collar and one chain. At the far left, an old sailor keeps the same face, white moustache, blue brimmed storm hat tied under his chin and cream cable-knit sweater under a navy coat; his mouth is closed. Next to him, nearest the crystal, an older woman keeps the same face, dark skin, grey hair pinned up, brass goggles on her forehead and oil-stained overalls. At the right, a young woman keeps the same face, wild red curls, brass goggles on her forehead, freckles and soot, cream shirt and brown leather vest; her mouth is closed, her chin is up and her eyes are hard. All three look worn out. Finish their bodies so they run naturally out of the bottom of the picture. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/board/shot_07_start.png --wait --wait-timeout 20m
```

- [ ] Exactly three people, matching the Tobin, Odessa and Mirren portraits
- [ ] Nobody smiles and no teeth. Mirren and Tobin both smile in their portraits
- [ ] Each has one collar and one chain
- [ ] One crystal in one ring

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Show the user all three. Go on only if Cassian matches his portrait with the scar on the correct eye, the captain matches the prologue movie, and the crew are three people who aren't smiling.

## Batch 2: The other stills (15 credits)

Finish every first and last frame. Five of these are edits of earlier pictures, so the rooms and faces match: 2 from its last frame, 11 from 1, 10 from 8, and 9's last from its first.

### Shot 2, the chair turns: first frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_02.png`. Needs `shot_02_end.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. It is a few seconds earlier: the chair is turned completely away from us, towards the windows, so we see only its tall, plain crimson leather back and gold top rail. The man is hidden behind it. Only one forearm can be seen, at the right edge of the chair: a white sleeve with a blue and gold cuff, his hand resting on the arm of the chair. No face, no hair, no epaulettes. Keep the table, the tricorne, the goblet, the windows, the light and the camera exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/stills/shot_02_end.png --wait --wait-timeout 20m
```

- [ ] Only the back of the chair and one sleeve. No head above the chair
- [ ] Table, hat and windows line up with the last frame. Flick between the two

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 1, the wrong prison: first frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_01.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Wide shot of a grand war room aboard an Imperial airship: tall amber glass panes glowing with lamplight along the back wall, dark walnut panels, brass chandelier, gold banner, crimson carpet with gold edging. We see only the back of a tall, broad-shouldered man with natural adult proportions at the right of the picture, from the thighs up. His face is hidden. Never turn him around. He has shaggy brown hair, a red headband tied at the back, a dark navy coat with rolled sleeves, one brown strap across his back, a wide belt with pouches and a coil of rope, and a curved cutlass with a brass hand guard held low in his right hand. He faces the far wall. In the middle of the room stands a long map table. Behind the table, a tall crimson leather chair with a gold top rail is turned AWAY from us, so we see only its plain back. One forearm rests on the arm of that chair: a white sleeve with a blue and gold cuff. Whoever sits there is hidden. An old crimson pirate tricorne with a white plume lies at the left end of the table, and a gold goblet at the right end. Nobody else is in the room. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/board/shot_01_start.png --wait --wait-timeout 20m
```

- [ ] The captain is seen from behind only, tall, with his cutlass and brass guard
- [ ] The chair is turned away, and only a white and blue sleeve shows. If a face or hair shows, reject it: the next shot is the reveal
- [ ] The crimson tricorne with the white plume is on the table
- [ ] Exactly one man standing, no guards

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 11, see to it: first frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_11.png`. Needs `shot_01.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. A few minutes later in the same room, from the same camera. The chair behind the table is now empty and turned to face us. Behind the table, a little left of the chair, a grey-haired man in a white admiral'"'"'s coat and a long crimson cape stands with his back to us, facing the windows. At the left of the room, two stern Imperial guards stand side by side facing the man at the right: tall navy shakos, navy coats with white cross-belts, white trousers, black boots, each holding one cutlass low. The tricorne lies beside the empty chair. Keep the man at the right exactly as he is, still with his back to us and his face hidden. Keep the room, the light and the camera the same. Exactly four people. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/stills/shot_01.png --wait --wait-timeout 20m
```

- [ ] Four people: two guards, Cassian from behind, the captain from behind
- [ ] The room matches shot 1. Flick between the two stills
- [ ] The captain still has his back to us

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 4, the emperor's table: first frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_04.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium shot from slightly below of a man about sixty standing at the left of the picture, waist up. He keeps the same face: slicked-back grey hair, short grey goatee, pale blue eyes, and one thin scar running down over the eye on the left of the picture. He wears the same white and blue admiral'"'"'s coat with a high gold-trimmed blue collar, a polished gold neck plate, thick gold rope epaulettes and medals, and a deep crimson cape behind his shoulders. No hat. Finish his coat so it runs naturally out of the bottom of the picture. His arms hang at his sides, out of frame. He looks to the right, at someone just out of frame, mouth closed, chin a little raised. Behind him, tall amber glass panes and, at the right, the empty crimson chair. The old crimson tricorne with a white plume lies on the table at the lower right. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/board/shot_04_start.png --wait --wait-timeout 20m
```

- [ ] Same face, scar and uniform as shot 2's last frame
- [ ] His eyes look RIGHT
- [ ] One tricorne, on the table, not on his head
- [ ] Both arms attached and no spare hands

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 5, the others: first frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_05.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Close-up of a man of about thirty at the right of the picture, turned to the left. He keeps the same face, stubble, shaggy dark brown hair and red headband knotted behind his head at the right, a dark navy coat with an open collar, a cream shirt and one brown leather strap across his chest. His eyes are fixed on someone out of frame at the left. His jaw is tight and his mouth is closed. Behind him, softly out of focus, a dark crimson padded wall. Cool blue light on him, with one edge of warm gold from the left. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/board/shot_05_start.png --wait --wait-timeout 20m
```

- [ ] Same man, coat and light as shot 3, only closer
- [ ] Jaw tight, mouth closed, no teeth
- [ ] He faces LEFT, with the headband knot at the right

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 6, dragged back up: first frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_06.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Extreme wide shot at night, high above dark indigo clouds, with one small full moon at the upper left. In the middle hangs a large, badly damaged pirate airship: scorched and torn red and cream striped balloons, broken masts, a burnt dark wooden hull, nose tipped a little down. Above her, at the upper left and the upper right, two smaller Imperial warships, each with two white and navy striped balloons over a blue, white and gold hull. Exactly one taut iron chain runs from each warship down to the damaged ship. They are hauling her up out of the clouds. Exactly three ships. No people. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/board/shot_06_start.png --wait --wait-timeout 20m
```

- [ ] Exactly three ships, one wrecked and two whole
- [ ] Red and cream stripes, so players know her as the Gale
- [ ] Two chains, both taut, each joined to a ship at both ends
- [ ] Night, one moon, no lettering

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 8, we were a family: first frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_08.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Tight close-up of a man of about thirty at the right of the picture, turned to the left. He keeps the same face, stubble, shaggy dark brown hair and red headband knotted behind his head at the right, a dark navy coat with an open collar, a cream shirt and one brown leather strap across his chest. At the left edge, very close to us and far out of focus, the back of another man'"'"'s white coat with a gold rope epaulette. The captain'"'"'s eyes are fixed on that man'"'"'s face, out of frame above the epaulette. His eyes are wet, his jaw is clenched and his mouth is closed. Behind him a dark crimson wall, out of focus. Cool blue light, with one edge of warm gold from the left. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/board/shot_08_start.png --wait --wait-timeout 20m
```

- [ ] Same captain as shots 3 and 5
- [ ] The shoulder at the left is blurred, white and gold, with no face
- [ ] Mouth closed, no teeth, no tears running

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 10, the offer: first frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_10.png`. Needs `shot_08.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. A few seconds later, strong cyan light shines on the captain'"'"'s face, hair and coat from the left, from something glowing just out of frame. The warm gold edge light is gone and the wall behind him is darker. His brow is low, his jaw is set and his eyes are hard and steady, no longer wet. His mouth is closed. Keep his face, hair, headband, coat, strap, position and the camera exactly the same, and keep the blurred white shoulder with the gold epaulette at the left edge. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/stills/shot_08.png --wait --wait-timeout 20m
```

- [ ] Same captain as shot 8, still facing LEFT with the headband knot at the right
- [ ] Cyan light comes from the left, the same colour as the harness in shot 9
- [ ] Hard eyes, mouth closed, no teeth
- [ ] The shoulder at the left is still blurred, with no face

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 9, the harness: first frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_09.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium close-up of a man about sixty at the left of the picture. He keeps the same face: slicked-back grey hair, short grey goatee, pale blue eyes, and one thin scar running down over the eye on the left of the picture. He wears the same white and blue admiral'"'"'s coat with a high gold-trimmed blue collar, a polished gold neck plate, thick gold rope epaulettes and medals, and a deep crimson cape behind his shoulders. No hat. His one visible hand, at the right, holds the front edge of his coat, ready to open it. The coat is still closed. A thin line of cyan light leaks from under it. He looks to the right, at someone just out of frame, mouth closed. Tall amber glass panes behind him. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/board/shot_09_start.png --wait --wait-timeout 20m
```

- [ ] Same Cassian as shots 2 and 4
- [ ] Coat closed, with one hand on it

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 9, the harness: last frame (1.5 credits)

Save as `cutscenes/a3_tartarus_war_room/stills/shot_09_end.png`. Needs `shot_09.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. A few seconds later, he has pulled the front of his coat open to the right with that one hand. Underneath, strapped tightly across his chest just below the gold neck plate, is a brass harness with one round, glowing cyan core in the middle, held by dark leather straps. Its cyan light shines up on his chin, collar and eyes. A few thin threads of blue lightning crawl over the coat. The amber windows behind him are dimmer. Keep his face, scar, hair, expression, position and the camera exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a3_tartarus_war_room/stills/shot_09.png --wait --wait-timeout 20m
```

- [ ] One round cyan core in one brass frame, strapped to his chest below the gold neck plate and above y = 560
- [ ] One visible hand with five fingers
- [ ] The face and scar haven't changed. Flick between the two stills

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Run `python3 tools/cutscene.py build a3_tartarus_war_room --animatic`. Shots 5, 6 and 10 are then finished, because they are free camera moves. Show the user, and settle every join here, where a fix costs 1.5 credits.

## Batch 3: The two reveals and the break (23 credits)

The clips that carry the scene: the chair turning, the coat opening, and the captain's face between them.

### Shot 2, the chair turns: clip (7 credits)

Save as `cutscenes/a3_tartarus_war_room/shots/shot_02.mp4`. Needs `shot_02.png`, `shot_02_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 7 --prompt 'The tall chair swivels slowly and smoothly round until the man sitting in it faces us. He comes to rest and looks calmly past us to the right. He does not get up. His mouth stays closed. The table, the hat and the goblet do not move. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a3_tartarus_war_room/stills/shot_02.png --end-image cutscenes/a3_tartarus_war_room/stills/shot_02_end.png --wait --wait-timeout 20m
```

- [ ] The chair turns like furniture. It does not melt into a man
- [ ] His face holds still once it arrives
- [ ] He has turned round and settled by 2.5 seconds, before his first line

**If takes keep failing, or credits run out:** Free: `camera` tier with `"turn": [1.7, 0.15]`. It cuts from the chair's back to his face on the music sting, like a comic panel.

### Shot 9, the harness: clip (9 credits)

Save as `cutscenes/a3_tartarus_war_room/shots/shot_09.mp4`. Needs `shot_09.png`, `shot_09_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 9 --prompt 'He holds his stare without moving for four seconds. Then he slowly pulls his coat open with the one hand. Cyan light spills out over his chin and collar. The glowing core in the brass harness pulses, and thin threads of blue lightning crawl over his coat. The amber light behind him dims. His eyes stay on the right of the frame and catch the cyan light. His mouth stays closed. Slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a3_tartarus_war_room/stills/shot_09.png --end-image cutscenes/a3_tartarus_war_room/stills/shot_09_end.png --wait --wait-timeout 20m
```

- [ ] The harness is uncovered, not grown
- [ ] Lightning stays thin and off his eyes. He only transforms in Act 4
- [ ] His mouth stays closed

**If takes keep failing, or credits run out:** Free: `camera` tier with `"turn": [5.0, 0.3]`. It cuts from closed to open on the lightning crack.

### Shot 8, we were a family: clip (7 credits)

Save as `cutscenes/a3_tartarus_war_room/shots/shot_08.mp4`. Needs `shot_08.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 7 --prompt 'He holds the stare. The muscle in his jaw tightens. His eyes shine, and he blinks once, slowly. His breath catches and his shoulders rise. His mouth stays closed. The blurred white shoulder at the left stays completely still. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a3_tartarus_war_room/stills/shot_08.png --wait --wait-timeout 20m
```

- [ ] His expression stays small. If he sobs or snarls, reject it
- [ ] The shoulder never turns into a second face

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.05]`. Do this one last: it is the clip most worth paying for after Cassian's.

**Stop here.** If Cassian's face holds in both reveals, the rest is safe to buy. If the chair or the coat melts, use the free versions named under those shots and don't pay again.

## Batch 4: The rest (30 credits)

In order of need. If credits run out partway, use the free version named under each shot that is left.

### Shot 7, her hold: clip (5 credits)

Save as `cutscenes/a3_tartarus_war_room/shots/shot_07.mp4`. Needs `shot_07.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'The cyan light swells and sinks once, like a slow breath. The older woman lifts her eyes to the crystal. The old sailor'"'"'s head sinks a little. The young woman does not move and keeps staring straight at us. The chains sway slightly. All mouths stay closed. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a3_tartarus_war_room/stills/shot_07.png --wait --wait-timeout 20m
```

- [ ] Nobody appears or disappears
- [ ] The chains don't melt or change number

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.07]`. The light won't pulse, but the sound does.

### Shot 11, see to it: clip (6 credits)

Save as `cutscenes/a3_tartarus_war_room/shots/shot_11.mp4`. Needs `shot_11.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 6 --prompt 'The two guards walk forward side by side from the left towards the man at the right and raise their cutlasses. He brings his own cutlass up in front of him and sets his feet, with his back to us the whole time. The man in the crimson cape at the windows never turns round. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a3_tartarus_war_room/stills/shot_11.png --wait --wait-timeout 20m
```

- [ ] Three swords, one each, and none for Cassian
- [ ] Nobody is hit. The fight that follows starts with everyone unhurt
- [ ] Cassian never looks round

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.07]`, and let the sword sounds start the fight.

### Shot 4, the emperor's table: clip (10 credits)

Save as `cutscenes/a3_tartarus_war_room/shots/shot_04.mp4`. Needs `shot_04.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 10 --prompt 'He takes one slow step towards us and to the right, and stops. He looks down at the old crimson hat for a moment, then back up to the right. His face does not change. The medals shift as he breathes. His mouth stays closed. Slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a3_tartarus_war_room/stills/shot_04.png --wait --wait-timeout 20m
```

- [ ] The scar stays over the same eye
- [ ] Medals and epaulettes keep their number
- [ ] His mouth stays closed through all three lines

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.12]`. If credits are short, cut this clip to 5 seconds and hold its last frame with the still.

### Shot 3, they told me: clip (4 credits)

Save as `cutscenes/a3_tartarus_war_room/shots/shot_03.mp4`. Needs `shot_03.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'He stares to the left and does not blink. His brow slowly loosens from anger into disbelief. He swallows once. His mouth stays closed. Very slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a3_tartarus_war_room/stills/shot_03.png --wait --wait-timeout 20m
```

- [ ] The face doesn't drift
- [ ] His mouth stays closed

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.06]`.

### Shot 1, the wrong prison: clip (5 credits)

Save as `cutscenes/a3_tartarus_war_room/shots/shot_01.mp4`. Needs `shot_01.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'The man at the right takes one slow step into the room and stops, with his back to us the whole time. His sword arm sinks a little. The hand on the chair arm lifts one finger and taps once. The lamplight wavers. Slow push in towards the chair. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Faces stay restrained: mouths closed, nobody speaks, no grins, no teeth showing.' --start-image cutscenes/a3_tartarus_war_room/stills/shot_01.png --wait --wait-timeout 20m
```

- [ ] He never turns round
- [ ] The chair stays turned away

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.08]`. The stillness suits an empty-looking room.

**Stop here.** Build the movie and review it before paying for any retake.

## Finish

1. `python3 tools/cutscene.py build a3_tartarus_war_room`, then look at `out/sheet.png` and `out/joins.png`. Fix every FAIL line.
2. Ask the user to watch it with sound. You can't hear it.
3. Only when the user asks for it in the game, follow step 7 of `CLAUDE.md` and these notes:

   - Phase: mission `a3_tartarus`, "The War Room". Add `"movie": "a3_tartarus_war_room"` to it in `campaign_content.json`.
   - After a movie the game still plays the phase's in-engine scene and `lines` (`CampaignScreens.ContinueAfterMovie`), so remove `"cutscene": "a3_tartarus_the_war_room"` and set `"lines": []`, or the scene plays twice.
   - Move `Resources/Cutscenes/a3_tartarus_the_war_room.json` out of `Resources`, because `CutsceneTests` fail on a scene file no phase plays. Ask the user where to keep it. Don't delete it.
   - The movie leaves out three parts of the script's lines, listed in `brief.md`. Nothing later depends on them.
   - `script.md` is written from those lines, so they will drop out of it. Ask the user whether `gen_story_docs.py` should learn to print movie lines first.
   - The game's name card, "GRAND ADMIRAL CASSIAN", isn't in the movie. His name is on the dialogue box from his first line.
   - Cassian wears no hat here, as in his portrait. His 3D model wears a navy one. If that jars in the later fights, ask the user which to change.
   - The movie shows the captain in his prologue outfit. In Act 3 the game's default is the navy captain's coat, and the player may have picked another style, so the fights around the movie will look different.
   - This movie answers "The Mutiny", so it lands best if that one is in the game first.
   - Run `python3 tools/gen_story_docs.py` in the Unity project, then `unity-clone-test --filter CutsceneTests`.
