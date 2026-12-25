# Shoot sheet: The Price of Power

Written by `python3 tools/ready.py a4_price_of_power` on 2026-12-24. Don't edit it by hand: change `cutscene.json` and run that again.

- **Movie:** 10 shots, 42 seconds
- **Left to make:** 22 paid jobs, 59.5 credits for one take each. Allow about 80 with retakes
- **Storyboard:** approved 2026-12-24

## Before you start

1. Run `python3 tools/ready.py a4_price_of_power` again. It catches script lines, prices and files that changed while this waited.
2. Run `higgsfield workspace status` for the balance, and only start a batch it covers.
3. Show the user the batch below, with its price, and wait for a yes. One yes covers one batch, one take each. Ask again for retakes.
4. Run every command from the project folder.

For each job: run the command, download the result to the file named, open it, and go through its checks. Rename a rejected take, such as `shot_02_reject1.png`. Never delete one. Log every job in `brief.md`, good or bad.

## Batch 1: Look test (3 credits)

Find out whether the transformed Cassian, the chamber with both men, and the captain facing left all look right, for the price of three pictures.

### Shot 6, the price: last frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_06_end.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium close-up of a man about sixty whose long, wild grey hair, streaked with bright blue, blows loose around his face. He has a short grey goatee, pale blue eyes, and a raw, dark red burn scar that forks down over the eye on the left of the picture and across that cheek. He is a little left of the middle of the picture. His teeth are clenched in fury and pain, and he glares to the right at someone just out of frame. He wears a white admiral'"'"'s coat with blue lapels, a high blue collar with gold scrollwork, a polished gold neck plate, thick gold rope epaulettes and medals. No cape and no hat. The gold grips of two curved swords show behind his shoulders. Strapped across his chest just below the neck plate is a brass harness with one round, blinding cyan core. Natural, branching blue-white lightning, thin and jagged like a real storm, fills the air behind him but never crosses his face. Torn, curling scraps of burning crimson cloth and tiny glowing orange sparks blow past to the right, in different sizes, some blurred by speed. Behind him the huge faceted cyan crystal blazes, badly cracked, with fine, jagged, natural cracks like broken ice, in a dark iron engine chamber. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/board/shot_06_end_ref.png --wait --wait-timeout 20m
```

- [ ] Matches the CassianUnleashed portrait: wild grey hair with blue streaks, forked red scar on the LEFT, clenched teeth
- [ ] No cape. One harness, one core
- [ ] He is at the left of the middle, eyes about y = 250
- [ ] Lightning branches like a real storm, with no straight zigzag lines. Embers are sparks and torn cloth, not flat triangles

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 3, the captain listens: first frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_03.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Close-up of the captain: a rugged man of about thirty with stubble and shaggy dark brown hair over a red headband knotted at the right of the picture, a dark navy coat with a brown strap across the chest, and a cream shirt. He is at the right of the picture and faces LEFT, towards someone just out of frame. His brow is low, but there is hurt in his eyes. Mouth closed. Cyan light from the left falls across his face. Behind him at the left, out of focus, the cracked cyan crystal. Behind him at the right, dark iron and a purple storm sky. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/board/shot_03_ref.png --wait --wait-timeout 20m
```

- [ ] Matches `bible/characters/CaptainHeist.png` and faces LEFT
- [ ] Headband knot at the RIGHT
- [ ] Mouth closed, no smirk
- [ ] No straight edges left over from the collage in his coat

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Show the user all three. Go on only if the transformed Cassian matches his portrait with the scar on the correct eye, and the captain matches the prologue movie.

## Batch 2: The other stills (16.5 credits)

Finish every first and last frame. Four are edits of earlier pictures, so faces and props match: 6 from its last frame, 5's and 9's last from their first, and 7 from 3.

### Shot 6, the price: first frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_06.png`. Needs `shot_06_end.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. It is a few seconds earlier, before the lightning changed him. His hair is short, neat and slicked straight back, plain grey with no blue in it. The scar over his eye is one thin, old, faded line, and his cheek is unburnt. His mouth is closed and his face is braced against pain. A deep crimson cape hangs behind his shoulders. The crystal behind him is dimmer, there are no embers, and only a few threads of lightning crawl over his coat. The core on his chest is bright white. Keep his face, age, goatee, coat, neck plate, epaulettes, harness, the sword grips, his position and the camera exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/stills/shot_06_end.png --wait --wait-timeout 20m
```

- [ ] The same man in the same place. Flick between the two: only hair, scar, mouth, cape and lightning change
- [ ] Matches the CassianAdmiral portrait

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 2, on one knee: first frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_02.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Medium shot of a man about sixty with slicked-back grey hair, a short grey goatee, pale blue eyes, and one thin scar running down over the eye on the left of the picture, down on one knee at the left of the picture. His head is bowed and tilted with pain, but his eyes look up to the right, at someone just out of frame. He wears a white admiral'"'"'s coat with blue lapels, a high gold-trimmed blue collar, a polished gold neck plate, thick gold rope epaulettes and medals, and a deep crimson cape. No hat. The gold grips of two curved swords show behind his shoulders, crossed on his back. Strapped across his chest is a brass harness with one round cyan core, glowing. One hand presses against his ribs beside the harness. His other hand grips the hilt of a straight sword that stands point-down in front of him at the right. Mouth closed. Behind him, out of focus, the cracked cyan crystal and its brass ring. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/board/shot_02_ref.png --wait --wait-timeout 20m
```

- [ ] Matches the CassianAdmiral portrait, with the scar on the LEFT
- [ ] Exactly two hands, one on his ribs and one on the sword
- [ ] One round cyan core on his chest

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 4, i thought we could be free: first frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_04.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Close-up of a man about sixty with slicked-back grey hair, a short grey goatee, pale blue eyes, and one thin scar running down over the eye on the left of the picture, at the left of the picture, looking to the right at someone just out of frame. He wears a white admiral'"'"'s coat with blue lapels, a high gold-trimmed blue collar, a polished gold neck plate, thick gold rope epaulettes and medals, and a deep crimson cape. No hat. The gold grips of two curved swords show behind his shoulders, crossed on his back. He looks bitter, like a man admitting he was wrong: brow heavy, jaw tight, mouth closed. Weak cyan light rises onto his chin from below. Behind him, out of focus, the cracked cyan crystal and dark iron. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/board/shot_04_ref.png --wait --wait-timeout 20m
```

- [ ] Same Cassian as shot 2
- [ ] The scar is on the LEFT

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 5, the dial: first frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_05.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Extreme close-up insert of a man'"'"'s chest. Across the frame is a heavy brass harness, bolted and scratched, held by dark leather straps over a dark waistcoat, with a white coat and blue gold-edged lapels open at both sides and the lower edge of a gold neck plate at the top. On the left of the harness is one round cyan core, glowing weakly. On the right of it is a round brass dial with one dark red pointer and a ring of small notches. The pointer points left, at a low setting. One hand reaches in from the lower right, in a white sleeve with a blue and gold cuff, its fingers on the dial. No face. No numbers, letters or writing anywhere. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/board/shot_05_ref.png --wait --wait-timeout 20m
```

- [ ] One hand with five fingers, one dial, one core
- [ ] No letters or numbers on the dial

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 5, the dial: last frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_05_end.png`. Needs `shot_05.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. A few seconds later, the brass dial has been turned all the way round, so its dark red pointer now points to the lower right. The round core is blinding white in the middle with a cyan glow, and natural, branching blue-white lightning, thin and jagged like a real storm, bursts out of it across the whole picture. Cyan light floods the brass, the coat and the hand. Keep the harness, straps, coat, hand and camera exactly the same. No numbers, letters or writing. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/stills/shot_05.png --wait --wait-timeout 20m
```

- [ ] Same harness, same camera, pointer now at the lower right. Flick between the two
- [ ] The core is almost white

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 7, the blast reaches him: first frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_07.png`. Needs `shot_03.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. A moment later, a blinding cyan-white glare hits the captain from the left. His hair and the loose ends of his headband blow back to the right. His eyes are narrowed against the light and his jaw is clenched, mouth closed. The background at the left is almost white. Keep his face, headband, coat, strap, position and the camera exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/stills/shot_03.png --wait --wait-timeout 20m
```

- [ ] Same captain as shot 3, still facing LEFT
- [ ] The light comes from the left

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 8, to the bone: first frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_08.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Close-up of one hand gripping the gold and black handle of a large curved silver sword, raised in front of us at the right of the middle, blade pointing up. The sleeve is white with a blue and gold cuff. Glowing cracks, dark red at the edges and white inside, run from the wrist over the back of the hand to the knuckles, like burns lit from within. Blue lightning crawls up the blade. Behind the hand at the left, far out of focus, a man about sixty whose long, wild grey hair, streaked with bright blue, blows loose around his face. He has a short grey goatee, pale blue eyes, and a raw, dark red burn scar that forks down over the eye on the left of the picture and across that cheek. Behind him, the glow of a huge cyan crystal. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/board/shot_08_ref.png --wait --wait-timeout 20m
```

- [ ] One hand with four fingers and a thumb around one handle
- [ ] The burns look like light under the skin. No blood
- [ ] The man behind is blurred, with blue-streaked hair

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 9, the tired moment: first frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_09.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Close-up of a man about sixty whose long, wild grey hair, streaked with bright blue, blows loose around his face. He has a short grey goatee, pale blue eyes, and a raw, dark red burn scar that forks down over the eye on the left of the picture and across that cheek. He is at the left of the picture, looking to the right at someone just out of frame. For one moment the anger has gone. His brow is smooth, his eyes are tired, old and a little frightened, and his mouth is closed. He wears a white admiral'"'"'s coat with blue lapels, a high blue collar with gold scrollwork, a polished gold neck plate, thick gold rope epaulettes and medals. No cape and no hat. Cyan light glows on his chin from below. No lightning near his face. Behind him, out of focus and dim, the cracked cyan crystal. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/board/shot_09_ref.png --wait --wait-timeout 20m
```

- [ ] The same man as shot 6's last frame, but tired, with his mouth CLOSED
- [ ] Forked red scar on the LEFT

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 9, the tired moment: last frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_09_end.png`. Needs `shot_09.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. A moment later, his fury has come back. His brow is low, his eyes blaze, and his teeth are clenched. Bright cyan light floods up from below, and natural, branching blue-white lightning, thin and jagged like a real storm, spreads behind him but never crosses his face. His hair lifts. The crystal behind him blazes. Keep his face, scar, hair colour, goatee, coat, position and the camera exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/stills/shot_09.png --wait --wait-timeout 20m
```

- [ ] The same face and place, now furious, teeth clenched. Flick between the two

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 10, guard up: first frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_10.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Wide shot, tilted a few degrees because the ship is listing. The place is the engine chamber of an airship: a huge faceted cyan crystal column, badly cracked and leaking light, with fine, jagged, natural cracks like broken ice, inside a tilted brass ring, with dark iron walls and a purple storm sky beyond. On the left stands a man about sixty whose long, wild grey hair, streaked with bright blue, blows loose around his face. He has a short grey goatee, pale blue eyes, and a raw, dark red burn scar that forks down over the eye on the left of the picture and across that cheek, at his full height, teeth clenched, with a large curved silver and gold sword raised in each hand. He wears a white admiral'"'"'s coat with blue lapels, a high blue collar with gold scrollwork, a polished gold neck plate, thick gold rope epaulettes and medals. No cape and no hat, with white trousers and tall black boots. A brass harness with one blazing cyan core is strapped across his chest. Lightning spreads from him across the deck. On the right, close to us, stands the captain, seen only from behind: shaggy brown hair, red headband, dark navy coat with sleeves rolled to the elbow, one brown strap across his back, a wide belt with pouches and rope, brown fingerless gloves, and a cutlass in his right hand. We see only his back. Never turn him around. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/board/shot_10_ref.png --wait --wait-timeout 20m
```

- [ ] The same room and camera as shot 1. Cassian left, the captain right, from behind
- [ ] Exactly two curved swords, one in each hand

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 10, guard up: last frame (1.5 credits)

Save as `cutscenes/a4_price_of_power/stills/shot_10_end.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses and which side everyone is on. Low, dramatic medium-wide shot at the instant three blades meet. The place is the engine chamber of an airship: a huge faceted cyan crystal column, badly cracked and leaking light, with fine, jagged, natural cracks like broken ice, inside a tilted brass ring, with dark iron walls and a purple storm sky beyond. On the left, towering, a man about sixty whose long, wild grey hair, streaked with bright blue, blows loose around his face. He has a short grey goatee, pale blue eyes, and a raw, dark red burn scar that forks down over the eye on the left of the picture and across that cheek, teeth clenched, swinging two large curved silver and gold swords down together, one in each hand. He wears a white admiral'"'"'s coat with blue lapels, a high blue collar with gold scrollwork, a polished gold neck plate, thick gold rope epaulettes and medals. No cape and no hat. A brass harness with one blazing cyan core is strapped across his chest. On the right and much lower, the captain is seen only from behind: shaggy brown hair, red headband, dark navy coat with rolled sleeves, a brown strap across his back. He is crouched low and blocks with one raised cutlass in a brown fingerless glove. We see only his back. Never turn him around. The blades cross in the middle in a burst of white and cyan light. Lightning spreads from the crossing. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_price_of_power/board/shot_10_end_ref.png --wait --wait-timeout 20m
```

- [ ] Cassian is higher than the captain. It's shot 1 the other way round
- [ ] Three blades meet in the flare

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Run `python3 tools/cutscene.py build a4_price_of_power --animatic`. Shot 3 is then finished, because it's a free camera move. Show the user, and settle every join here, where a fix costs 1.5 credits.

## Batch 3: The transformation, the tired moment and the clash (13 credits)

The three clips that carry the scene.

### Shot 6, the price: clip (5 credits)

Save as `cutscenes/a4_price_of_power/shots/shot_06.mp4`. Needs `shot_06.png`, `shot_06_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'Lightning erupts from the core on his chest and races up his neck. He throws his shoulders back and clenches his teeth. His neat grey hair bursts loose and grows wild, and bright blue streaks run through it. The scar over his eye splits and burns dark red. The crimson cape behind him burns away into glowing embers that blow past us to the right. He ends still, breathing hard, glaring to the right. The camera shakes slightly, then settles. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_price_of_power/stills/shot_06.png --end-image cutscenes/a4_price_of_power/stills/shot_06_end.png --wait --wait-timeout 20m
```

- [ ] His face stays the same man all the way through
- [ ] The hair grows out of his own hair. He isn't swapped for someone else
- [ ] His eyes stay visible through the lightning

**If takes keep failing, or credits run out:** Free: `camera` tier with `"turn": [1.0, 0.12]`, a white flash between his two faces. Dearer: `hero` tier (Seedance) at 7 credits a second, 35 for this shot. Ask the user first.

### Shot 9, the tired moment: clip (4 credits)

Save as `cutscenes/a4_price_of_power/shots/shot_09.mp4`. Needs `shot_09.png`, `shot_09_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'He holds still for two seconds, tired and sad. Then his eyes narrow, his brow drops, and he clenches his teeth in fury. The cyan light flares, lightning spreads behind him, and his hair lifts. His eyes never leave the right of the frame. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_price_of_power/stills/shot_09.png --end-image cutscenes/a4_price_of_power/stills/shot_09_end.png --wait --wait-timeout 20m
```

- [ ] The sadness lasts at least two seconds
- [ ] Only his expression changes. His face doesn't change shape
- [ ] He doesn't speak

**If takes keep failing, or credits run out:** Free: `camera` tier with `"turn": [2.7, 0.25]`. The fury arrives on the thunder.

### Shot 10, guard up: clip (4 credits)

Save as `cutscenes/a4_price_of_power/shots/shot_10.mp4`. Needs `shot_10.png`, `shot_10_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'The man on the left charges straight at the captain and swings both curved swords down together. The captain drops low and throws his cutlass up to block. The three blades crash together between them in a burst of white and cyan light that fills the frame. The captain is never turned to face us. Fast, heavy, one clear impact at the end. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_price_of_power/stills/shot_10.png --end-image cutscenes/a4_price_of_power/stills/shot_10_end.png --wait --wait-timeout 20m
```

- [ ] No extra swords or arms
- [ ] The hit lands at about 3 seconds. Move the clash sound if it doesn't
- [ ] Nobody is cut

**If takes keep failing, or credits run out:** Free: `camera` tier with `"turn": [2.7, 0.15]`. The clash and the flare hide the jump.

**Stop here.** Shot 6 decides everything. If his face holds, go on. If it fails twice, ask the user: use the free flash version, or pay 35 credits for Seedance.

## Batch 4: The rest (27 credits)

In order of need. If credits run out partway, use the free version named under each shot that is left.

### Shot 5, the dial: clip (5 credits)

Save as `cutscenes/a4_price_of_power/shots/shot_05.mp4`. Needs `shot_05.png`, `shot_05_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'The hand turns the brass dial slowly clockwise, all the way round, then lets go. As it turns, the cyan core flares from dim to blinding white, and lightning jumps out of it across the whole frame. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_price_of_power/stills/shot_05.png --end-image cutscenes/a4_price_of_power/stills/shot_05_end.png --wait --wait-timeout 20m
```

- [ ] The dial turns like a machine part and doesn't melt
- [ ] The dial is at full and the core is white by 4 seconds. The flash into shot 6 starts there

**If takes keep failing, or credits run out:** Free: `camera` tier with `"turn": [2.5, 0.2]`. It jumps from low to full on the charge sound.

### Shot 4, i thought we could be free: clip (4 credits)

Save as `cutscenes/a4_price_of_power/shots/shot_04.mp4`. Needs `shot_04.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'For a moment he is bitter and still. Then he rises slowly to his feet, so his face lifts a little in the frame, and the regret in his eyes hardens into anger. His eyes never leave the right of the frame. Thin threads of blue lightning begin to crawl over his collar. His mouth stays closed. Slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_price_of_power/stills/shot_04.png --wait --wait-timeout 20m
```

- [ ] He rises only a little. He doesn't leave the frame
- [ ] Lightning stays on the coat, off his eyes
- [ ] His mouth stays closed

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.1]`.

### Shot 7, the blast reaches him: clip (3 credits)

Save as `cutscenes/a4_price_of_power/shots/shot_07.mp4`. Needs `shot_07.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'A blast of wind and cyan light hits him from the left. He leans into it and raises one bare forearm, in a brown fingerless glove, across the front of his chin to shield himself. His hair and headband whip back to the right. His eyes stay open over his arm. His mouth stays closed. The camera shakes slightly. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_price_of_power/stills/shot_07.png --wait --wait-timeout 20m
```

- [ ] One arm comes up, with one hand and five fingers
- [ ] His eyes stay visible above his arm
- [ ] He never turns away

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1.1, 1]`, a short pull back, as if he is pushed.

### Shot 2, on one knee: clip (5 credits)

Save as `cutscenes/a4_price_of_power/shots/shot_02.mp4`. Needs `shot_02.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'He breathes hard, winces, then slowly lifts his head and looks up to the right. The core on his chest flickers. His hands stay where they are. His mouth stays closed. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_price_of_power/stills/shot_02.png --wait --wait-timeout 20m
```

- [ ] He lifts his head once. His face doesn't change shape
- [ ] His mouth stays closed

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.08]`.

### Shot 8, to the bone: clip (3 credits)

Save as `cutscenes/a4_price_of_power/shots/shot_08.mp4`. Needs `shot_08.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'The hand tightens on the sword and trembles. The glowing burns creep from the wrist up to the knuckles. Lightning runs up the blade. The blurred man behind does not move. Camera locked. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_price_of_power/stills/shot_08.png --wait --wait-timeout 20m
```

- [ ] The fingers don't merge with the handle
- [ ] The burns spread slowly towards the knuckles

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.06]`.

### Shot 1, it's over: clip (7 credits)

Save as `cutscenes/a4_price_of_power/shots/shot_01.mp4`.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 7 --prompt 'Slow push in. The cracked crystal pulses unevenly, and small shards drift down from it. Steam leaks across the deck. The kneeling man breathes hard. The captain does not move or turn round. Nobody speaks. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_price_of_power/stills/shot_01.png --wait --wait-timeout 20m
```

- [ ] The captain never turns round
- [ ] Cassian stays on his knee

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.07]`. The lines carry this shot.

**Stop here.** Build the movie and review it before paying for any retake.

## Finish

1. `python3 tools/cutscene.py build a4_price_of_power`, then look at `out/sheet.png` and `out/joins.png`. Fix every FAIL line.
2. Ask the user to watch it with sound. You can't hear it.
3. Only when the user asks for it in the game, follow step 7 of `CLAUDE.md` and these notes:

   - Phase: mission `a4_final`, "The Price of Power". Add `"movie": "a4_price_of_power"` to it in `campaign_content.json`.
   - That phase plays only if the player took the enemy ship. Keep its condition as it is.
   - After a movie the game still plays the phase's in-engine scene and `lines` (`CampaignScreens.ContinueAfterMovie`), so remove `"cutscene": "a4_final_the_price_of_power"` and set `"lines": []`, or the scene plays twice.
   - Move `Resources/Cutscenes/a4_final_the_price_of_power.json` out of `Resources`, because `CutsceneTests` fail on a scene file no phase plays. Ask the user where to keep it. Don't delete it.
   - `script.md` is written from those lines, so they will drop out of it. Ask the user whether `gen_story_docs.py` should learn to print movie lines first.
   - The game's name card, "CASSIAN, SOVEREIGN WARLORD", isn't in the movie. If the user wants it, the next fight could show it.
   - The captain wears his prologue outfit. In Act 4 the game's default is the Admiral outfit with a plumed hat, so the fights around the movie will look different.
   - The game puts the captain on the left in these fights and the movie puts him on the right, as in the War Room movie. Cassian's scar would be on the wrong eye if he were flipped.
   - His harness was introduced in the War Room movie, so this one lands best if that is in the game first.
   - Run `python3 tools/gen_story_docs.py` in the Unity project, then `unity-clone-test --filter CutsceneTests`.
