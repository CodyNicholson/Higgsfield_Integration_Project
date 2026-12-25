# Shoot sheet: A World of Thieves

Written by `python3 tools/ready.py a4_world_of_thieves` on 2026-12-25. Don't edit it by hand: change `cutscene.json` and run that again.

- **Movie:** 13 shots, 59.3 seconds
- **Left to make:** 23 paid jobs, 66.5 credits for one take each. Allow about 90 with retakes
- **Storyboard:** approved 2026-12-25

## Before you start

1. Run `python3 tools/ready.py a4_world_of_thieves` again. It catches script lines, prices and files that changed while this waited.
2. Run `higgsfield workspace status` for the balance, and only start a batch it covers.
3. Show the user the batch below, with its price, and wait for a yes. One yes covers one batch, one take each. Ask again for retakes.
4. Run every command from the project folder.

For each job: run the command, download the result to the file named, open it, and go through its checks. Rename a rejected take, such as `shot_02_reject1.png`. Never delete one. Log every job in `brief.md`, good or bad.

## Batch 1: Look test (4.5 credits)

Find out whether the three-layer sky, the room with both men, and Cassian's tired face all look right, for the price of three pictures.

### Shot 4, the whole sky: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_04.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. A vast view of a sky in three layers, one above the other, seen from far away. At the bottom, rust-brown smog and murky olive cloud, where patched, rusty scrap airships strip an old wreck. Across the middle, a bright blue river of wind with long white streaks, where slim teal smugglers'"'"' airships race along in a line. At the top, a deep blue sky with cream and gold cloud and a low golden sun, where a huge white and gold palace-ship floats between two white and navy warships. All the airships hang below long balloons. The higher the layer, the richer and brighter it is. Soft banks of cloud separate the layers. No people, no flags with writing. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/board/shot_04_ref.png --wait --wait-timeout 20m
```

- [ ] Three layers, rust at the bottom, blue in the middle, gold at the top
- [ ] The palace-ship matches the game's Sun-Throne: white hull, gold spire with a cyan tip
- [ ] No writing on any ship

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 1, beaten: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_01.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Wide shot, tilted a few degrees because the ship is listing. The place is the engine chamber of an airship: a huge faceted cyan crystal column, badly cracked and leaking light, with fine, jagged, natural cracks like broken ice, with dark iron walls and a purple storm sky beyond. On the left, a man about sixty with long, wild grey hair streaked with bright blue, a short grey goatee, tired pale blue eyes, and a raw, dark red burn scar that forks down over the eye on the left of the picture and across that cheek, sits slumped on the deck with his back against a curved, broken piece of a big brass ring that has fallen to the deck, one knee up, beaten. He wears a scorched white admiral'"'"'s coat with blue lapels, a high blue collar with gold scrollwork, a polished gold neck plate, thick gold rope epaulettes and medals. No cape and no hat. Strapped across his chest just below the neck plate is a scorched brass harness with one round cyan core, cracked and glowing weakly. Two curved silver and gold swords lie on the deck between the two men, out of his reach. He looks to the right at the captain. On the right, close to us, stands the captain, seen only from behind: shaggy brown hair, red headband, dark navy coat with sleeves rolled to the elbow, one brown strap across his back, a wide belt with pouches and rope, brown fingerless gloves, and a cutlass held low in his right hand. We see only his back. Never turn him around. Give both men natural adult proportions, with heads the same size. Thin blue-grey smoke hangs low over the deck. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/board/shot_01_ref.png --wait --wait-timeout 20m
```

- [ ] Cassian sits on the LEFT, the captain stands on the RIGHT, seen only from behind
- [ ] Scar on the LEFT, no hat, no cape
- [ ] Exactly two curved swords on the deck, none on his back
- [ ] Cassian's face is above y = 560, clear of the dialogue box

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 2, it still wasn't enough: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_02.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium shot of a man about sixty with long, wild grey hair streaked with bright blue, a short grey goatee, tired pale blue eyes, and a raw, dark red burn scar that forks down over the eye on the left of the picture and across that cheek. He sits at the left of the picture, leaning back against a curved, broken piece of a big brass ring that has fallen to the deck, looking to the right at someone just out of frame. He wears a scorched white admiral'"'"'s coat with blue lapels, a high blue collar with gold scrollwork, a polished gold neck plate, thick gold rope epaulettes and medals. No cape and no hat. Strapped across his chest just below the neck plate is a scorched brass harness with one round cyan core, cracked and glowing weakly. His head rests back against the brass. He is worn out, and almost amused at himself. Mouth closed. Behind him, out of focus, the cracked cyan crystal with fine, natural cracks like broken ice, and dark iron. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/board/shot_02_ref.png --wait --wait-timeout 20m
```

- [ ] Matches the CassianUnleashed portrait, but tired and with his mouth CLOSED
- [ ] Forked red scar on the LEFT
- [ ] No swords on his back

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Show the user all three. Go on only if the sky reads as three layers, and Cassian matches the transformed Cassian in The Price of Power.

## Batch 2: The other stills (15 credits)

Finish every first frame. Five are edits of earlier pictures, so faces and rooms match: 6 and 12 from 3, 10 from 8, 11 from 5, and 13 from 1.

### Shot 3, was it worth it: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_03.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Close-up of the captain: a rugged man of about thirty with stubble and shaggy dark brown hair over a red headband knotted at the right of the picture, a dark navy coat with a brown strap across the chest, and a cream shirt. He is at the right of the picture and faces LEFT, looking a little down at someone just out of frame. He has won, but he isn'"'"'t glad. His brow is low and there is hurt in his eyes. Mouth closed. Dim cyan light from the left falls across his face. Behind him at the left, out of focus, the cracked cyan crystal with fine, natural cracks. Behind him at the right, dark iron and a purple storm sky. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/board/shot_03_ref.png --wait --wait-timeout 20m
```

- [ ] Matches `bible/characters/CaptainHeist.png` and faces LEFT
- [ ] Headband knot at the RIGHT
- [ ] Mouth closed, no smirk
- [ ] No straight edges left over from the collage in his coat

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 5, we are all thieves: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_05.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Close-up of a man about sixty with long, wild grey hair streaked with bright blue, a short grey goatee, tired pale blue eyes, and a raw, dark red burn scar that forks down over the eye on the left of the picture and across that cheek. He is at the left of the picture, looking to the right at someone just out of frame. He wears a scorched white admiral'"'"'s coat with blue lapels, a high blue collar with gold scrollwork, a polished gold neck plate, thick gold rope epaulettes and medals. No cape and no hat. His face is still and certain, with no anger left in it. Mouth closed. Weak cyan light on his chin from below. Behind him, out of focus, a curved, broken piece of a big brass ring that has fallen to the deck, and the dim cracked cyan crystal with fine, natural cracks. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/board/shot_05_ref.png --wait --wait-timeout 20m
```

- [ ] The same man as shot 2
- [ ] Forked red scar on the LEFT, mouth CLOSED

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 7, tired of running: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_07.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Shot from low down, over the captain'"'"'s shoulder. On the left, a man about sixty with long, wild grey hair streaked with bright blue, a short grey goatee, tired pale blue eyes, and a raw, dark red burn scar that forks down over the eye on the left of the picture and across that cheek, sits slumped on the deck with his back against a curved, broken piece of a big brass ring that has fallen to the deck, one knee up and one hand resting on it. He wears a scorched white admiral'"'"'s coat with blue lapels, a high blue collar with gold scrollwork, a polished gold neck plate, thick gold rope epaulettes and medals. No cape and no hat. Strapped across his chest just below the neck plate is a scorched brass harness with one round cyan core, cracked and glowing weakly. He looks up to the right at the captain. On the right, large and close to us, the captain'"'"'s head and shoulder, seen only from behind: shaggy brown hair, red headband, dark navy coat, one brown strap across his back. We see only his back. Never turn him around. The captain has gone down on one knee, so their heads are level. Give both men natural adult proportions. Behind them, the dim cracked cyan crystal with fine, natural cracks, and dark iron. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/board/shot_07_ref.png --wait --wait-timeout 20m
```

- [ ] Cassian LEFT, the captain RIGHT, seen only from behind
- [ ] No swords, no cape
- [ ] Hands have five fingers

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 8, the coat: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_08.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium close-up of a man about sixty with long, wild grey hair streaked with bright blue, a short grey goatee, tired pale blue eyes, and a raw, dark red burn scar that forks down over the eye on the left of the picture and across that cheek. He sits at the left of the picture, leaning back against a curved, broken piece of a big brass ring that has fallen to the deck, looking to the right and a little down. He wears a scorched white admiral'"'"'s coat with blue lapels, a high blue collar with gold scrollwork, a polished gold neck plate, thick gold rope epaulettes and medals. No cape and no hat. Strapped across his chest just below the neck plate is a scorched brass harness with one round cyan core, cracked and glowing weakly. His bare hand, with thin dark red burns across the back of it, holds the edge of the blue and gold lapel, as if he is feeling the cloth. Mouth closed. He looks at the coat as a bad bargain. Behind him, out of focus, the dim cracked cyan crystal with fine, natural cracks. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/board/shot_08_ref.png --wait --wait-timeout 20m
```

- [ ] The same man as shot 2, scar on the LEFT
- [ ] One hand, five fingers, on the lapel
- [ ] Burns, no blood
- [ ] One harness, one core

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 9, it only runs one way: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_09.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Extreme close-up of a scorched brass device strapped across a man'"'"'s chest with brown leather straps, over a white coat with blue and gold lapels. On its left, one round glass core, cracked, glowing a weak cyan. On its right, a round brass dial with a dark red pointer, turned as far as it goes, and seven small glowing cyan marks around it, with no numbers and no letters. A man'"'"'s bare hand, with thin dark red burns across the back, reaches in from the lower right, his fingers on the pointer. White sleeve, blue cuff with a gold edge. Soot around the core. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/board/shot_09_ref.png --wait --wait-timeout 20m
```

- [ ] Matches the harness in The Price of Power shot 5: core LEFT, dial RIGHT
- [ ] No numbers or letters
- [ ] One hand, five fingers

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 6, it lands: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_06.png`. Needs `shot_03.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. A moment later, the captain has lowered his eyes. He looks down and to the left, eyelids low, ashamed, because he knows it is true of him too. His brow has softened and his mouth is closed. Move a little closer to his face. Keep his face, headband, coat, strap, the light and which way he faces exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/stills/shot_03.png --wait --wait-timeout 20m
```

- [ ] The same captain as shot 3, still facing LEFT
- [ ] His eyes look DOWN, but aren't shut
- [ ] Ashamed, not angry

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 10, he was used: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_10.png`. Needs `shot_08.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. A moment later, his hand has dropped out of the picture. His head is bowed, chin low, and he looks down at the glowing core on his chest. His brow is heavy with bitter understanding. Mouth closed. The light on his chest is weaker. Keep his face, scar, hair, goatee, coat, harness, position and the camera exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/stills/shot_08.png --wait --wait-timeout 20m
```

- [ ] The same man and place as shot 8
- [ ] He looks DOWN at the harness
- [ ] Mouth CLOSED

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 11, finish it: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_11.png`. Needs `shot_05.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. Move closer, so his face fills the left and middle of the picture. He looks up and to the right at someone standing over him, just out of frame. His eyes are wet and wide open, pleading, with all his pride gone. His mouth is closed. Keep his face, scar, hair, goatee, collar, the light and the background exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/stills/shot_05.png --wait --wait-timeout 20m
```

- [ ] The same man as shot 5, closer
- [ ] Forked red scar on the LEFT
- [ ] Pleading, not angry, mouth CLOSED

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 12, for Ria: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_12.png`. Needs `shot_03.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. Seen from lower down, looking up at him. The captain now stands tall. His jaw is set, his eyes are hard and clear, and he looks down and to the left at someone below, out of frame. Mouth closed. The cyan light from the left is brighter. Keep his face, headband, coat, strap and which way he faces exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/stills/shot_03.png --wait --wait-timeout 20m
```

- [ ] The same captain as shot 3, facing LEFT
- [ ] We look UP at him

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 13, she's dropping: first frame (1.5 credits)

Save as `cutscenes/a4_world_of_thieves/stills/shot_13.png`. Needs `shot_01.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. A few minutes later, the smoke has gone and the room is dimmer. The crystal glows weakly. Keep both men, their poses, the two swords on the deck, the fallen brass ring, the room and the camera exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_world_of_thieves/stills/shot_01.png --wait --wait-timeout 20m
```

- [ ] The same room and men as shot 1

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Run `python3 tools/cutscene.py build a4_world_of_thieves --animatic`. Shots 3, 6 and 8 are then finished, because they're free camera moves. Show the user, and settle every join here, where a fix costs 1.5 credits.

## Batch 3: The sky, the plea and the answer (19 credits)

The three clips that carry the scene.

### Shot 11, finish it: clip (6 credits)

Save as `cutscenes/a4_world_of_thieves/shots/shot_11.mp4`. Needs `shot_11.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 6 --prompt 'He holds the captain'"'"'s gaze, just out of frame at the right, pleading. For three seconds he hardly moves. Then his strength goes. His eyes fall, his shoulders sink, and he breathes out. His mouth stays closed. Very slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_world_of_thieves/stills/shot_11.png --wait --wait-timeout 20m
```

- [ ] He holds the look for about three seconds before his eyes fall
- [ ] His face stays the same man all the way through
- [ ] No tears running, no sobbing

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.12]`. The eyes do the work.

### Shot 4, the whole sky: clip (7 credits)

Save as `cutscenes/a4_world_of_thieves/shots/shot_04.mp4`. Needs `shot_04.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 7 --prompt 'The camera rises slowly and steadily from the rusty smog, up past the blue wind, towards the white and gold palace-ship in the sun. The clouds drift. The scrap ships bob, the teal ships slide to the right along the wind, and the palace-ship hangs still. The ships keep their shapes. One smooth move. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_world_of_thieves/stills/shot_04.png --wait --wait-timeout 20m
```

- [ ] The camera only goes up
- [ ] Ships don't melt, merge or multiply

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.4]`. The still already shows every layer.

### Shot 12, for Ria: clip (6 credits)

Save as `cutscenes/a4_world_of_thieves/shots/shot_12.mp4`. Needs `shot_12.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 6 --prompt 'He rises into the frame until he stands tall. He looks down at the man on the deck, just out of frame at the lower left. For a moment there is grief in his eyes. Then his jaw sets, and at the end he lifts his head and looks away, up and to the left. His mouth stays closed. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_world_of_thieves/stills/shot_12.png --wait --wait-timeout 20m
```

- [ ] He never turns to the right
- [ ] His face stays the same man
- [ ] Grief, then resolve. No smirk

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1.08, 1]`.

**Stop here.** If Cassian's face drifts in shot 11 twice, use the free push in. Ask the user before a third take.

## Batch 4: The rest (28 credits)

In order of need. If credits run out partway, use the free version named under each shot that is left.

### Shot 9, it only runs one way: clip (5 credits)

Save as `cutscenes/a4_world_of_thieves/shots/shot_09.mp4`. Needs `shot_09.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'The fingers push hard against the pointer, trying to turn it back. The pointer doesn'"'"'t move at all. The hand trembles, gives up, and slides away out of the bottom right of the frame. The core flickers. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_world_of_thieves/stills/shot_09.png --wait --wait-timeout 20m
```

- [ ] The pointer NEVER moves
- [ ] One hand, and it leaves the frame

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.05]`. The line says what the hand can't.

### Shot 13, she's dropping: clip (4 credits)

Save as `cutscenes/a4_world_of_thieves/shots/shot_13.mp4`. Needs `shot_13.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'For one second nothing moves. Then the crystal flares blinding cyan-white, new cracks race across it, and the whole room lurches and tilts to the right. Sparks fall from above. The two swords slide across the deck to the right. The captain staggers one step and looks up at the crystal, still with his back to us. The slumped man doesn'"'"'t get up. The camera shakes. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_world_of_thieves/stills/shot_13.png --wait --wait-timeout 20m
```

- [ ] The captain never shows us his face
- [ ] The crystal cracks but stays whole
- [ ] Cassian stays down
- [ ] The tilt is to the right

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.16]` and the `drop` sound. A flash at 57.2 covers the missing movement.

### Shot 1, beaten: clip (5 credits)

Save as `cutscenes/a4_world_of_thieves/shots/shot_01.mp4`. Needs `shot_01.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'The smoke thins and drifts to the right. The light of the crystal sinks from bright to dim. The slumped man'"'"'s shoulders drop as he breathes out. The captain slowly lowers his cutlass and doesn'"'"'t turn round. Very slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_world_of_thieves/stills/shot_01.png --wait --wait-timeout 20m
```

- [ ] The captain never turns round
- [ ] The swords stay where they are

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.08]`.

### Shot 10, he was used: clip (4 credits)

Save as `cutscenes/a4_world_of_thieves/shots/shot_10.mp4`. Needs `shot_10.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'He stares down at the core on his chest as its light flickers. Slowly he understands, and his jaw tightens. At the end he starts to lift his eyes to the right. His mouth stays closed. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_world_of_thieves/stills/shot_10.png --wait --wait-timeout 20m
```

- [ ] His eyes start to come up only at the end
- [ ] His face doesn't change shape

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1.06, 1]`, a slow pull back.

### Shot 7, tired of running: clip (4 credits)

Save as `cutscenes/a4_world_of_thieves/shots/shot_07.mp4`. Needs `shot_07.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'The slumped man lets his head rest back against the brass and his eyes drift up, past the captain, remembering. His hand slides off his knee. The captain stays still. Slow push in past the captain'"'"'s shoulder. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_world_of_thieves/stills/shot_07.png --wait --wait-timeout 20m
```

- [ ] The captain never turns round
- [ ] Cassian doesn't stand up

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.06]`.

### Shot 5, we are all thieves: clip (3 credits)

Save as `cutscenes/a4_world_of_thieves/shots/shot_05.mp4`. Needs `shot_05.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'He looks straight at the captain, just out of frame, and doesn'"'"'t blink. Then he gives one small, slow nod. His mouth stays closed. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_world_of_thieves/stills/shot_05.png --wait --wait-timeout 20m
```

- [ ] He hardly moves
- [ ] His eyes never leave the right of the frame

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.06]`.

### Shot 2, it still wasn't enough: clip (3 credits)

Save as `cutscenes/a4_world_of_thieves/shots/shot_02.mp4`. Needs `shot_02.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'He breathes out through his nose. One corner of his closed mouth lifts for a moment, then falls. The glow on his chest flickers. His eyes stay on the right of the frame. Slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_world_of_thieves/stills/shot_02.png --wait --wait-timeout 20m
```

- [ ] The smile is tiny, mouth closed, and it goes
- [ ] His face stays the same man

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.07]`.

**Stop here.** Build the movie and review it before paying for any retake.

## Finish

1. `python3 tools/cutscene.py build a4_world_of_thieves`, then look at `out/sheet.png` and `out/joins.png`. Fix every FAIL line.
2. Ask the user to watch it with sound. You can't hear it.
3. Only when the user asks for it in the game, follow step 7 of `CLAUDE.md` and these notes:

   - Phase: mission `a4_final`, "A World of Thieves". Add `"movie": "a4_world_of_thieves"` to it in `campaign_content.json`.
   - That phase plays only if the player took the enemy ship. Keep its condition as it is.
   - After a movie the game still plays the phase's in-engine scene and `lines` (`CampaignScreens.ContinueAfterMovie`), so remove `"cutscene": "a4_final_a_world_of_thieves"` and set `"lines": []`, or the scene plays twice.
   - Move `Resources/Cutscenes/a4_final_a_world_of_thieves.json` out of `Resources`, because `CutsceneTests` fail on a scene file no phase plays. Ask the user where to keep it. Don't delete it.
   - `script.md` is written from those lines, so they will drop out of it. Ask the user whether `gen_story_docs.py` should learn to print movie lines first.
   - The next phase, "The Valves", starts with Rook shouting that the ship is dropping, and shows Cassian lying flat. The movie ends with him sitting against the fallen ring, which is close enough.
   - The movie says "End his thievery, Captain." where the game says the captain's name.
   - It lands best after The Price of Power, which shows the dial being turned, and For the Free Skies, which shows Ria being hit.
   - Run `python3 tools/gen_story_docs.py` in the Unity project, then `unity-clone-test --filter CutsceneTests`.
