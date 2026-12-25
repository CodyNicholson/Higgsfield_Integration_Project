# Shoot sheet: The Prime Lift-Core

Written by `python3 tools/ready.py a5_prime_lift_core` on 2026-12-24. Don't edit it by hand: change `cutscene.json` and run that again.

- **Movie:** 10 shots, 41.5 seconds
- **Left to make:** 21 paid jobs, 52.5 credits for one take each. Allow about 71 with retakes
- **Storyboard:** approved 2026-12-24

## Before you start

1. Run `python3 tools/ready.py a5_prime_lift_core` again. It catches script lines, prices and files that changed while this waited.
2. Run `higgsfield workspace status` for the balance, and only start a batch it covers.
3. Show the user the batch below, with its price, and wait for a yes. One yes covers one batch, one take each. Ask again for retakes.
4. Run every command from the project folder.

For each job: run the command, download the result to the file named, open it, and go through its checks. Rename a rejected take, such as `shot_02_reject1.png`. Never delete one. Log every job in `brief.md`, good or bad.

## Batch 1: Look test (4.5 credits)

Three hard things for the price of three pictures: the transformed Emperor, Rachit, and the hall with everyone in it.

### Shot 9, one will: first frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_09.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Medium close-up at the left of the middle of a stern man of about sixty-five with a white beard and moustache, whose long silver hair, streaked with bright cyan, streams upwards and back as if in a gale. His eyes are solid glowing gold with no pupils, and thin cracks of light run across his forehead. He wears a gold laurel crown with a gear at the front, and heavy ivory and gold plate armour with a high gold collar and round gold gears on the chest. He looks straight out, slightly to the right of us and down, calm and merciless. Mouth closed. Thin threads of cyan and gold lightning crawl over his shoulders but never cross his face. Behind him, out of focus, a huge blazing cyan crystal in gold rings, chips of floating marble, and a dark blue hurricane turning slowly around the hall, in wide rings of cloud. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_09_start.png --wait --wait-timeout 20m
```

- [ ] Matches the portrait: gold eyes, streaming cyan and silver hair, gear on the crown
- [ ] He is LEFT of the middle and looks RIGHT
- [ ] Mouth closed, no snarl and no smile
- [ ] His chin is above y = 560, clear of the dialogue box

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 5, corvus, stop: first frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_05.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Medium close-up at the right of the picture of a man of about thirty-five with brown skin, messy black hair, a short black beard, brass goggles with amber lenses pushed up on his forehead, and a deep crimson coat with gold scrollwork and a high collar. A glass tube of crackling light in a brass frame shows over his shoulder at the right of the picture. He holds one open hand up in front of him, palm out towards the left of the picture, to stop someone. Four fingers and one thumb. He looks to the left with fear and guilt in his eyes. Lips parted. Cyan light from the left falls on his face and coat. Behind him, out of focus, a white column with a gold cap, and a blue sky that has begun to darken. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_05_start.png --wait --wait-timeout 20m
```

- [ ] He is on the RIGHT and looks LEFT
- [ ] Goggles on his forehead, crimson and gold coat, light tube at the RIGHT of the picture
- [ ] One raised hand, five digits, and it isn't touching his chin
- [ ] His chin is above y = 560, clear of the dialogue box

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 1, enough: first frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_01.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Wide shot from behind the heroes, inside an open marble throne hall on top of a flying palace: white columns with gold caps, a low marble platform with a gold edge, a gold throne with a dark red seat, and rising behind the throne a huge faceted cyan crystal held in three gold rings. There are no walls or ceiling, only sky. The sky is calm: a deep blue sky with thin white clouds, over an endless floor of golden cloud. At the left, on his feet in front of the crystal, stands a stern man of about sixty-five with short silver hair, a neatly trimmed white beard and moustache, pale grey eyes and a lined face. He wears a gold crown of laurel leaves with small clockwork gears at the front, an ivory robe with a high collar embroidered in gold, and a gold clasp with a glowing cyan stone at his chest, with a long ivory cape lined in gold, gold gloves and tall gold boots. Give him natural adult proportions. He faces us and the two men at the right. At the right, close to us and seen only from behind, stands a rugged man of about thirty with stubble and shaggy dark brown hair over a red headband knotted at the right of the picture, a dark navy coat with a brown strap across the chest, and a cream shirt, holding a curved cutlass low in his right hand. Beside him at the far right, also from behind, stands a man of the same height with messy black hair and a long deep crimson coat, with a glass tube of glowing light in a brass frame strapped to his back. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_01_start.png --wait --wait-timeout 20m
```

- [ ] The Emperor is on the LEFT, and the captain and Rachit on the RIGHT with their backs to us
- [ ] The Emperor has normal adult proportions, not the game model's big head
- [ ] The sky is calm and bright, with no storm yet
- [ ] The captain holds one cutlass, with one hand

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Show the user all three. Go on only if both faces match their portraits and the small Emperor in shot 1 has normal proportions.

## Batch 2: The other stills (15 credits)

Finish every frame. The Emperor's opening eyes are an edit of his first still, so his face can't change.

### Shot 7, eyes: first frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_07.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Close-up at the left of the middle of a stern man of about sixty-five with short silver hair, a neatly trimmed white beard and moustache, pale grey eyes and a lined face. He wears a gold crown of laurel leaves with small clockwork gears at the front, an ivory robe with a high collar embroidered in gold, and a gold clasp with a glowing cyan stone at his chest. His eyes are closed and his face is perfectly calm, as if he were listening to something. Mouth closed. Cyan light falls on him from the right. Behind him, out of focus, a huge cyan crystal in gold rings, and a dark blue hurricane turning slowly around the hall, in wide rings of cloud. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_07_start.png --wait --wait-timeout 20m
```

- [ ] The same man as shot 2, with his eyes CLOSED
- [ ] Calm, with no pain, unlike Cassian

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 7, eyes: last frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_07_end.png`. Needs `shot_07.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. A moment later, change only two things. His eyes are open and are now solid, bright glowing gold with no pupils, and they light his cheeks and brows. One thin, branching crack of golden light runs down his forehead from the crown. Keep his calm expression, closed mouth, beard, crown, robe, the background, the framing and the comic ink style exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/stills/shot_07.png --wait --wait-timeout 20m
```

- [ ] The same face and framing, with solid gold eyes

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 8, he rises: first frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_08.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Low, wide shot looking up, inside an open marble throne hall in a dark blue hurricane turning slowly around the hall, in wide rings of cloud: a white column with a gold cap at each side, and a low marble platform with a gold edge. In the middle, in front of a huge blazing cyan crystal in three gold rings, stands a stern man of about sixty-five with short silver hair, a neatly trimmed white beard and moustache, pale grey eyes and a lined face. He wears a gold crown of laurel leaves with small clockwork gears at the front, an ivory robe with a high collar embroidered in gold, and a gold clasp with a glowing cyan stone at his chest, with a long ivory cape lined in gold, gold gloves and tall gold boots. Give him natural adult proportions. His eyes glow solid gold and his arms are half raised at his sides, palms up. A few chips of marble float off the floor. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_08_start.png --wait --wait-timeout 20m
```

- [ ] He stands on the floor, in his ivory robe, eyes gold
- [ ] Natural adult proportions

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 8, he rises: last frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_08_end.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Low, wide shot looking up, inside an open marble throne hall in a dark blue hurricane turning slowly around the hall, in wide rings of cloud: a white column with a gold cap at each side, and a low marble platform with a gold edge. In the middle, floating well above the platform in front of a huge blazing cyan crystal, is a stern man of about sixty-five with a white beard and moustache, whose long silver hair, streaked with bright cyan, streams upwards and back as if in a gale. His eyes are solid glowing gold with no pupils, and thin cracks of light run across his forehead. He wears a gold laurel crown with a gear at the front, and heavy ivory and gold plate armour with a high gold collar and round gold gears on the chest. He also wears a long ivory cape lined in gold, and tall gold boots. Give him natural adult proportions. His arms are raised at his sides. Behind his shoulders, curved blades of cyan crystal hang in the air like broken rings. White and gold lightning leaps from him to both columns and the floor, and chips of marble float all round him. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_08_end.png --wait --wait-timeout 20m
```

- [ ] He floats clear of the platform in ivory and gold armour
- [ ] His whole head is in the picture

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 2, i'll do it myself: first frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_02.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Medium close-up at the left of the picture of a stern man of about sixty-five with short silver hair, a neatly trimmed white beard and moustache, pale grey eyes and a lined face. He wears a gold crown of laurel leaves with small clockwork gears at the front, an ivory robe with a high collar embroidered in gold, and a gold clasp with a glowing cyan stone at his chest. He looks to the right of the picture at someone just out of frame, cold and offended. Mouth closed. Behind him at the right, out of focus, a gold throne, a huge cyan crystal in gold rings, white columns, and a deep blue sky with thin white clouds, over an endless floor of golden cloud. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_02_start.png --wait --wait-timeout 20m
```

- [ ] He is on the LEFT and looks RIGHT
- [ ] Laurel crown with gears, white beard, cyan stone at his chest
- [ ] Mouth closed, no smile
- [ ] The whole crown is in the picture

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 10, stand against it: first frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_10.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Wide shot from behind the heroes, inside an open marble throne hall in a dark blue hurricane turning slowly around the hall, in wide rings of cloud: white columns with gold caps and a low marble platform. At the left, floating high above the platform in front of a huge blazing cyan crystal, is a stern man of about sixty-five with a white beard and moustache, whose long silver hair, streaked with bright cyan, streams upwards and back as if in a gale. His eyes are solid glowing gold with no pupils, and thin cracks of light run across his forehead. He wears a gold laurel crown with a gear at the front, and heavy ivory and gold plate armour with a high gold collar and round gold gears on the chest, with a long ivory cape, tall gold boots, and curved blades of cyan crystal in the air behind him. Give him natural adult proportions. Lightning leaps from him across the sky, and chips of marble float in the air. At the right, close to us and seen only from behind, stands a rugged man of about thirty with stubble and shaggy dark brown hair over a red headband knotted at the right of the picture, a dark navy coat with a brown strap across the chest, and a cream shirt, holding a curved cutlass low in his right hand. Beside him at the far right, also from behind, stands a man of the same height with messy black hair and a long deep crimson coat, with a glass tube of glowing light in a brass frame strapped to his back. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_10_start.png --wait --wait-timeout 20m
```

- [ ] The same framing as shot 1, now dark, with the Emperor above them
- [ ] The captain and Rachit are on the RIGHT with their backs to us
- [ ] One cutlass, held in one hand

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 6, the sky turns: first frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_06.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Very wide shot outside, in a deep blue sky with thin white clouds, over an endless floor of golden cloud. In the middle flies a grand palace-warship: a broad ivory hull with gun turrets, dark red and gold striped balloons along its sides, and a tall white tower in tiers with a gold spire that ends in a small cyan crystal. The crystal at the tip has just begun to glow. The ship points to the left. Nothing else in the sky. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_06_start.png --wait --wait-timeout 20m
```

- [ ] One ship, with a white tower and a gold spire in the middle
- [ ] Calm and bright, with only a small glow at the tip

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 6, the sky turns: last frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_06_end.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Very wide shot outside, in a dark blue hurricane turning slowly around the hall, in wide rings of cloud. In the middle flies a grand palace-warship: a broad ivory hull with gun turrets, dark red and gold striped balloons along its sides, and a tall white tower in tiers with a gold spire. The ship points to the left. One great bolt of white and gold lightning strikes the tip of the spire from above in a burst of cyan-white light. Two thinner bolts fall far away at the left and right. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_06_end.png --wait --wait-timeout 20m
```

- [ ] Dark hurricane, lightning on the spire

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 3, the palm: first frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_03.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Close-up insert. One hand in a plain gold metal glove, with a wide gold cuff and an ivory sleeve, comes in from the left of the picture and rests flat, fingers spread, on the smooth face of a huge cyan crystal. Exactly four fingers and one thumb. The crystal is made of large flat facets and glows softly from inside, a little brighter under the hand. A gold ring runs along the bottom of the picture. Nothing else. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_03_start.png --wait --wait-timeout 20m
```

- [ ] The arm comes in from the LEFT
- [ ] Four fingers and one thumb, flat on the crystal
- [ ] No dial, no harness, so it can't be mistaken for Cassian's

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 4, get ready: first frame (1.5 credits)

Save as `cutscenes/a5_prime_lift_core/stills/shot_04.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the designs and which side everyone is on. Close-up at the right of the picture of a rugged man of about thirty with stubble and shaggy dark brown hair over a red headband knotted at the right of the picture, a dark navy coat with a brown strap across the chest, and a cream shirt. He looks to the left of the picture, tense and ready. Mouth closed. Cyan light from the left falls on his face. Behind him, out of focus, a white column with a gold cap, and a blue sky with thin clouds. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a5_prime_lift_core/board/shot_04_start.png --wait --wait-timeout 20m
```

- [ ] He is on the RIGHT and looks LEFT
- [ ] Headband knotted at the right of the picture, no hat
- [ ] Matches his face in the finished prologue movie
- [ ] Cyan light comes from the LEFT

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Run `python3 tools/cutscene.py build a5_prime_lift_core --animatic`. Shots 2 and 4 are then finished, because they're free camera moves. Show the user, and settle every join here, where a fix costs 1.5 credits.

## Batch 3: The transformation (13 credits)

The three clips that carry the scene.

### Shot 7, eyes: clip (4 credits)

Save as `cutscenes/a5_prime_lift_core/shots/shot_07.mp4`. Needs `shot_07.png`, `shot_07_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'He stands with his eyes closed, calm, and breathes in once. For two seconds almost nothing moves. Then he opens his eyes, and they are solid glowing gold. A thin crack of light runs across his forehead. His face stays calm and his mouth stays closed. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a5_prime_lift_core/stills/shot_07.png --end-image cutscenes/a5_prime_lift_core/stills/shot_07_end.png --wait --wait-timeout 20m
```

- [ ] His eyes open once, after a pause
- [ ] He never grimaces and his mouth stays closed

**If takes keep failing, or credits run out:** Free: `camera` tier blending from the first still to the last, `"turn": [2.3, 0.15]`.

### Shot 8, he rises: clip (4 credits)

Save as `cutscenes/a5_prime_lift_core/shots/shot_08.mp4`. Needs `shot_08.png`, `shot_08_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'He rises slowly off the floor until he hangs in the air in front of the crystal. As he rises, his robe hardens into ivory and gold armour, his silver hair streams upwards and turns cyan at the ends, and curved blades of cyan crystal form in the air behind his shoulders. Lightning leaps from him to both columns, and chips of marble lift off the floor. His face stays calm. Slow tilt up with him. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a5_prime_lift_core/stills/shot_08.png --end-image cutscenes/a5_prime_lift_core/stills/shot_08_end.png --wait --wait-timeout 20m
```

- [ ] One smooth change, with no second man or extra arms

**If takes keep failing, or credits run out:** Free: `camera` tier blending from the first still to the last, `"turn": [1.4, 0.35]`, with a `flash` into shot 9.

### Shot 9, one will: clip (5 credits)

Save as `cutscenes/a5_prime_lift_core/shots/shot_09.mp4`. Needs `shot_09.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'He looks down at someone to the right, calm and merciless. His hair streams in the storm and lightning crawls over his armour. His gold eyes flare brighter. Behind him the clouds turn. His face hardly moves and his mouth stays closed. Slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a5_prime_lift_core/stills/shot_09.png --wait --wait-timeout 20m
```

- [ ] His face holds the whole way through

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.08]`.

**Stop here.** If shot 8 grows a second man or extra arms twice, use its free version and ask the user before a third take.

## Batch 4: The rest (20 credits)

In order of need. If credits run out partway, use the free version named under each shot that is left.

### Shot 6, the sky turns: clip (4 credits)

Save as `cutscenes/a5_prime_lift_core/shots/shot_06.mp4`. Needs `shot_06.png`, `shot_06_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'The ship hangs still. The sky does all the moving: the thin white clouds bend and begin to circle the spire, faster and faster, thickening into a dark blue hurricane with the spire at its centre. The golden light drains away. At the end, one great bolt of lightning strikes the tip of the spire from above. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a5_prime_lift_core/stills/shot_06.png --end-image cutscenes/a5_prime_lift_core/stills/shot_06_end.png --wait --wait-timeout 20m
```

- [ ] The clouds circle the spire and the ship doesn't move
- [ ] The ship doesn't change shape

**If takes keep failing, or credits run out:** Free: `camera` tier blending from the first still to the last, `"turn": [2.2, 0.9]`.

### Shot 10, stand against it: clip (3 credits)

Save as `cutscenes/a5_prime_lift_core/shots/shot_10.mp4`. Needs `shot_10.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'Wind and cyan light blast from the left towards the two men. Their hair and coats whip back to the right. The captain leans into it, plants his feet and lifts his cutlass in front of him. Neither man steps back, and neither turns round. Lightning strikes the floor between them and the floating man. Slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a5_prime_lift_core/stills/shot_10.png --wait --wait-timeout 20m
```

- [ ] They lean into the wind and don't step back
- [ ] The captain never turns to face us

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.06]`.

### Shot 5, corvus, stop: clip (6 credits)

Save as `cutscenes/a5_prime_lift_core/shots/shot_05.mp4`. Needs `shot_05.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 6 --prompt 'He takes half a step forward to the left with his open hand held out, pleading. The cyan light on his face grows stronger, and his eyes widen as he realises it isn'"'"'t working. His lips do not move. The light tube behind his shoulder flickers faster. Slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a5_prime_lift_core/stills/shot_05.png --wait --wait-timeout 20m
```

- [ ] No lip movement and no extra hands

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.08]`. The line does most of the work.

### Shot 1, enough: clip (4 credits)

Save as `cutscenes/a5_prime_lift_core/shots/shot_01.mp4`. Needs `shot_01.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'Slow push in towards the man at the left. He draws himself up to his full height and lifts his chin, out of breath but furious. The two men at the right hold their ground with their backs to us, and their coats stir in the wind. The crystal glows a little brighter. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a5_prime_lift_core/stills/shot_01.png --wait --wait-timeout 20m
```

- [ ] The captain never turns to face us

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.07]`.

### Shot 3, the palm: clip (3 credits)

Save as `cutscenes/a5_prime_lift_core/shots/shot_03.mp4`. Needs `shot_03.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'The hand rests flat on the crystal and does not move. The crystal brightens under the palm, and thin threads of gold and white light run from the crystal into the glove and along the sleeve to the left, towards the man. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a5_prime_lift_core/stills/shot_03.png --wait --wait-timeout 20m
```

- [ ] The light runs from the crystal INTO the arm, to the left
- [ ] The hand doesn't move or change shape

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.05]`, and let the sound do the work.

**Stop here.** Build the movie and review it before paying for any retake.

## Finish

1. `python3 tools/cutscene.py build a5_prime_lift_core`, then look at `out/sheet.png` and `out/joins.png`. Fix every FAIL line.
2. Ask the user to watch it with sound. You can't hear it.
3. Only when the user asks for it in the game, follow step 7 of `CLAUDE.md` and these notes:

   - Phase: mission `a5_emperor`, "The Prime Lift-Core". Add `"movie": "a5_prime_lift_core"` to it in `campaign_content.json`, and keep `boardOnly`.
   - After a movie the game still plays the phase's in-engine shots and `lines` (`CampaignScreens.ContinueAfterMovie`), so remove its `cutscene` and set `"lines": []`, or the scene plays twice. `CutsceneTests` fails on a cutscene file that no phase plays, so move `Resources/Cutscenes/a5_emperor_the_prime_lift_core.json` out of `Resources` and keep it.
   - `script.md` is written from those lines, so they will drop out of it. Ask the user whether `gen_story_docs.py` should learn to print movie lines first.
   - The in-engine scene shows a "CORVUS, ASCENDANT" name banner. The movie doesn't. Ask the user if they want it on the fight that follows.
   - The next phase is the last fight, with the same song (`shattered_crown`). The movie's music fades out just before it.
   - Run `python3 tools/gen_story_docs.py` in the Unity project, then `unity-clone-test --filter CutsceneTests`.
