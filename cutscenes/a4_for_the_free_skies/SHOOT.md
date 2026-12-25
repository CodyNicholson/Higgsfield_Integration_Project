# Shoot sheet: For the Free Skies

Written by `python3 tools/ready.py a4_for_the_free_skies` on 2026-12-24. Don't edit it by hand: change `cutscene.json` and run that again.

- **Movie:** 10 shots, 34 seconds
- **Left to make:** 19 paid jobs, 42 credits for one take each. Allow about 57 with retakes
- **Storyboard:** approved 2026-12-24

## Before you start

1. Run `python3 tools/ready.py a4_for_the_free_skies` again. It catches script lines, prices and files that changed while this waited.
2. Run `higgsfield workspace status` for the balance, and only start a batch it covers.
3. Show the user the batch below, with its price, and wait for a yes. One yes covers one batch, one take each. Ask again for retakes.
4. Run every command from the project folder.

For each job: run the command, download the result to the file named, open it, and go through its checks. Rename a rejected take, such as `shot_02_reject1.png`. Never delete one. Log every job in `brief.md`, good or bad.

## Batch 1: Look test (4.5 credits)

Two new faces and both ships, for the price of three pictures. Shot 4 matters most, because shots 4 and 6 are both made from it.

### Shot 4, she sees it: first frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_04.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the ship designs and which side everything is on. Medium close-up on the deck of a small wooden airship in a storm. In the middle, a lean woman of about thirty with short, messy black hair, shaved close over the ear at the left of the picture, round brass goggles pushed up on her forehead, brown eyes, freckles across her nose, a small scar on her chin, and a brown leather flying vest with a high buckled collar over a cream shirt. She holds a wooden ship'"'"'s wheel at the lower right with one hand and looks ahead to the right, busy and confident, with no idea what is coming. Mouth closed. Behind her, out of focus, a wooden cabin with a lit window and a purple storm sky. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/board/shot_04_start.png --wait --wait-timeout 20m
```

- [ ] Matches Ria's portrait: goggles, freckles, shaved side at the LEFT of the picture
- [ ] She looks RIGHT, mouth closed, no grin
- [ ] One hand on the wheel, five fingers

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 1, she leads them in: first frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_01.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the ship designs and which side everything is on. Very wide shot. On the left, filling half the picture, looms a huge warship with a hull striped in black, crimson and gold, rows of cannons along her side, and one giant balloon with two smaller ones under it, all striped crimson and black with gold rings and gold nose caps. Her bow points left, towards us, so the cannons on her near side point right. On the right, much smaller, flies a small wooden airship with a cream and red striped hull, a little cabin with three lit windows, one cream sail at the bow, and two long, narrow gas balloons side by side above it, striped red and cream. She flies to the right and leads the others. Behind her at the upper right, three more small airships of the same kind, two with green and cream balloons and one with brown and cream, follow in a loose line. Around them, a violent purple storm sky with torn clouds and one white fork of lightning at the right, and a floor of dark violet cloud below. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/board/shot_01_start.png --wait --wait-timeout 20m
```

- [ ] The warship is on the LEFT and the small red and cream airship on the RIGHT
- [ ] The warship is crimson, black and gold, not the older cream and red
- [ ] The red and cream ship is the only one in those colours, so she stands out from the fleet
- [ ] She has two balloons side by side and one sail

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 8, lyra: first frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_08.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the ship designs and which side everything is on. Medium close-up. At the right, on the deck of another airship, a woman of about twenty-five with very long, wavy dark brown hair, part of it pinned up with pearls, a tall gold filigree tiara with small green stones and fine gold chains across her forehead, brown eyes, a high white collar embroidered with gold, a gold necklace with a green stone, and an emerald green mantle over a white and gold gown. She faces left and grips a wooden rail with one hand. Her brows are drawn up, her eyes are wide and wet, and her lips are slightly parted in shock. Orange firelight from the left falls on her. At the left, open purple storm sky. Ropes behind her at the right. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/board/shot_08_start.png --wait --wait-timeout 20m
```

- [ ] Matches Lyra's portrait: tiara, chains, dark wavy hair, green mantle, no harp
- [ ] She is on the RIGHT and faces LEFT
- [ ] Lips only slightly parted, not a scream
- [ ] Her chin is above y = 560, clear of the dialogue box

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Show the user all three. Go on only if Ria and Lyra match their portraits and the Gale is crimson, black and gold.

## Batch 2: The other stills (13.5 credits)

Finish every frame. Ria's three pictures and the two of her ship being hit are edits, so they match.

### Shot 4, she sees it: last frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_04_end.png`. Needs `shot_04.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'The same picture, one second later. Change only two things. Her eyes now look sharply to the left, wide with alarm, while her head stays where it is. Bright orange light from cannon fire comes from the left and falls across the left side of her face, her vest and the cabin behind her. Mouth closed. Keep her face, hair, goggles, clothes, the wheel, the framing and the comic ink style exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/stills/shot_04.png --wait --wait-timeout 20m
```

- [ ] The same woman, clothes and framing
- [ ] Her eyes look LEFT and orange light comes from the LEFT

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 6, for the free skies: first frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_06.png`. Needs `shot_04.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'The same woman at the same wheel, moments after her ship was hit. Keep her face, hair, goggles, vest and the framing exactly the same. Now the deck tilts, flames rise behind her on both sides and light her orange, and black smoke drifts across the top of the picture. There is a thin cut above the eyebrow at the left of the picture and soot on her cheeks. One hand grips the wheel, and the other is out of the picture. She looks straight ahead to the right with her chin up and her jaw set. She isn'"'"'t afraid. Mouth closed. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/stills/shot_04.png --wait --wait-timeout 20m
```

- [ ] The same woman as shot 4, with a small cut and soot
- [ ] Flames are behind her, never on her
- [ ] Her chin is above y = 560, clear of the dialogue box
- [ ] She looks RIGHT, mouth closed, no smile and no tears

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 5, hit: first frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_05.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the ship designs and which side everything is on. Wide shot from the side. In the middle flies a small wooden airship with a cream and red striped hull, a little cabin with three lit windows, one cream sail at the bow, and two long, narrow gas balloons side by side above it, striped red and cream, heading right. Three black cannonballs with orange streaks behind them come in from the left edge, about to hit her. One small brown and cream airship is far behind at the upper right. Around them, a violent purple storm sky with torn clouds and one white fork of lightning at the right, and a floor of dark violet cloud below. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/board/shot_05_start.png --wait --wait-timeout 20m
```

- [ ] She is whole and heads RIGHT, and the shots come from the LEFT

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 5, hit: last frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_05_end.png`. Needs `shot_05.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'The same small airship and the same storm, three seconds later. She has been hit. She now tilts with her bow pointing down to the lower right. A bright orange explosion bursts from her cabin, a second smaller one from the back of her balloon, and flames run along her deck. Thick black smoke streams up and to the left behind her. Broken planks and sparks fly. The cannonballs are gone. Keep her red and cream stripes, both balloons, the sail, the camera distance and the comic ink style exactly the same. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/stills/shot_05.png --wait --wait-timeout 20m
```

- [ ] The same ship, same colours, two balloons and one sail
- [ ] Her bow points down to the RIGHT

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 7, she falls: first frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_07.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the ship designs and which side everything is on. Wide shot, looking slightly down. In the middle, a small wooden airship with a cream and red striped hull, a little cabin with three lit windows, one cream sail at the bow, and two long, narrow gas balloons side by side above it, striped red and cream, burning and falling, with her bow pointing steeply down to the lower right. Flames cover her deck and balloons, and thick black smoke streams up to the upper left. Far off at the upper right, two small airships of the same kind watch. Around them, a violent purple storm sky with torn clouds and one white fork of lightning at the right, and a floor of dark violet cloud below. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/board/shot_07_start.png --wait --wait-timeout 20m
```

- [ ] The same ship as shot 5, burning, bow down to the RIGHT
- [ ] No people in the picture

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 3, broadside: first frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_03.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the ship designs and which side everything is on. Close view along the side of a huge warship, which fills the left two thirds of the picture. Her wooden hull is striped crimson, gold and black, with three rows of black iron cannons sticking out of gold-framed gun ports and pointing right. Above them, ropes, dark sails and the lower curve of a crimson and black balloon. At the right, open purple storm sky. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/board/shot_03_start.png --wait --wait-timeout 20m
```

- [ ] The cannons point RIGHT and none has fired yet
- [ ] The hull is crimson, gold and black

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 2, the order: first frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_02.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the ship designs and which side everything is on. Medium close-up. On the left, a man of about sixty stands on the quarterdeck of his warship: slicked-back grey hair, a short grey goatee, pale blue eyes, and one thin scar running down over the eye at the left of the picture. He wears a white admiral'"'"'s coat with blue lapels, a high gold-trimmed blue collar, a polished gold neck plate, thick gold rope epaulettes and medals, and a deep crimson cape. No hat. The gold grips of two curved swords show behind his shoulders, crossed on his back. Strapped across his chest is a brass harness with one round cyan core, glowing weakly. He looks past us to the right, calm and cold. Mouth closed. Behind him, out of focus, a ship'"'"'s wheel, a rail, and a purple storm sky. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/board/shot_02_start.png --wait --wait-timeout 20m
```

- [ ] He is on the LEFT and looks RIGHT
- [ ] Scar over the eye at the LEFT of the picture, no hat, crimson cape
- [ ] Mouth closed, no smirk
- [ ] His coat, medals and harness join up with no straight collage edges

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 9, the gale is waiting: first frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_09.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the ship designs and which side everything is on. Wide shot seen over the wooden rail of an airship. Coming towards us out of drifting black smoke, dead ahead and very large, is a huge warship with a hull striped in black, crimson and gold, rows of cannons along her side, and one giant balloon with two smaller ones under it, all striped crimson and black with gold rings and gold nose caps. Her bow points at us and slightly to the right, and her cannons stick out on both sides. Around them, a violent purple storm sky with torn clouds and one white fork of lightning at the right. Sparks drift in the air. No people in the picture. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/board/shot_09_end.png --wait --wait-timeout 20m
```

- [ ] Only a plain wooden rail and some rope show of our own ship
- [ ] The warship comes towards us, and is crimson, black and gold
- [ ] Smoke at both edges leaves her bow clear
- [ ] No people

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 10, let's finish this: first frame (1.5 credits)

Save as `cutscenes/a4_for_the_free_skies/stills/shot_10.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout, the poses, the ship designs and which side everything is on. Close-up of the captain: a rugged man of about thirty with stubble and shaggy dark brown hair over a red headband knotted at the right of the picture, a dark navy coat with a brown strap across the chest, and a cream shirt. He is at the right of the picture and faces LEFT, towards something just out of frame. His brow is low and his jaw is tight. He is angry, and he is grieving. Mouth closed. The last orange firelight from the left touches his face. Behind him, a purple storm sky and two ropes. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, cinematic light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/a4_for_the_free_skies/board/shot_10_start.png --wait --wait-timeout 20m
```

- [ ] Matches `bible/characters/CaptainHeist.png` and faces LEFT
- [ ] Headband knot at the RIGHT
- [ ] Mouth closed, no smirk
- [ ] His chin is above y = 560, clear of the dialogue box
- [ ] No straight edges left over from the collage in his coat

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Run `python3 tools/cutscene.py build a4_for_the_free_skies --animatic`. Shots 2, 9 and 10 are then finished, because they're free camera moves. Show the user, and settle every join here, where a fix costs 1.5 credits.

## Batch 3: Ria (11 credits)

The three clips that carry the scene.

### Shot 6, for the free skies: clip (4 credits)

Save as `cutscenes/a4_for_the_free_skies/shots/shot_06.mp4`. Needs `shot_06.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'The deck lurches and she steadies herself on the wheel. She breathes in, lifts her chin, and looks ahead, steady and proud. Flames ripple behind her and sparks blow past to the left. Mouth closed. Very slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_for_the_free_skies/stills/shot_06.png --wait --wait-timeout 20m
```

- [ ] Her face holds the whole way through
- [ ] One hand on the wheel, no extra hands

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.08]`. It is the peak, so retake it before you use this.

### Shot 5, hit: clip (4 credits)

Save as `cutscenes/a4_for_the_free_skies/shots/shot_05.mp4`. Needs `shot_05.png`, `shot_05_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'The cannonballs fly in from the left and hit the small airship. Two explosions tear open her cabin and the back of her balloon. Planks and sparks fly. She rolls, her bow drops towards the lower right, and black smoke streams up behind her. The camera shakes once, then holds. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_for_the_free_skies/stills/shot_05.png --end-image cutscenes/a4_for_the_free_skies/stills/shot_05_end.png --wait --wait-timeout 20m
```

- [ ] She is hit from the left
- [ ] She burns but doesn't break in two or vanish

**If takes keep failing, or credits run out:** Free: `camera` tier from the first still to the last, `"turn": [0.6, 0.08]`. The explosion sound hides the quick blend.

### Shot 4, she sees it: clip (3 credits)

Save as `cutscenes/a4_for_the_free_skies/shots/shot_04.mp4`. Needs `shot_04.png`, `shot_04_end.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'She steers, looking ahead to the right. Then orange light flares from the left and falls across her face. Her eyes snap to the left, towards the light, and her hand tightens on the wheel. Her head hardly moves. Mouth closed. The camera holds still. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_for_the_free_skies/stills/shot_04.png --end-image cutscenes/a4_for_the_free_skies/stills/shot_04_end.png --wait --wait-timeout 20m
```

- [ ] Her eyes move only once, after the light arrives

**If takes keep failing, or credits run out:** Free: `camera` tier blending from her first still to her last, `"turn": [1.3, 0.12]`.

**Stop here.** If her face drifts in shot 6 twice, ask the user before a third take.

## Batch 4: The rest (13 credits)

In order of need. If credits run out partway, use the free version named under each shot that is left.

### Shot 7, she falls: clip (3 credits)

Save as `cutscenes/a4_for_the_free_skies/shots/shot_07.mp4`. Needs `shot_07.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'The burning airship falls away from us, down and to the right, getting smaller. She sinks into the cloud floor and her fire glows orange through it, then dims. Her smoke hangs in the air. The camera holds still. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_for_the_free_skies/stills/shot_07.png --wait --wait-timeout 20m
```

- [ ] She falls away and gets smaller, and never flies back up
- [ ] She goes into the cloud, and the glow fades

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1.08, 1]`, cut to 2 seconds.

### Shot 3, broadside: clip (3 credits)

Save as `cutscenes/a4_for_the_free_skies/shots/shot_03.mp4`. Needs `shot_03.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'The camera holds still. The cannons fire one after another along the rows, from left to right, each with a bright orange flash and a burst of pale smoke. Cannonballs streak away to the right and out of the picture. The hull shudders. By the end, orange light and rolling smoke cover the guns. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_for_the_free_skies/stills/shot_03.png --wait --wait-timeout 20m
```

- [ ] Every shot flies RIGHT
- [ ] The hull and cannons keep their shape in the smoke

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.05]`, cut to 1.5 seconds, with the flash and sound doing the work.

### Shot 8, lyra: clip (3 credits)

Save as `cutscenes/a4_for_the_free_skies/shots/shot_08.mp4`. Needs `shot_08.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'She stares to the left at something falling. Her lips stay slightly parted and still. Her fingers tighten on the rail and her breath catches. The orange light on her face fades and leaves cold purple. Wind pulls at her hair. Very slow push in. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_for_the_free_skies/stills/shot_08.png --wait --wait-timeout 20m
```

- [ ] Her mouth doesn't move as if talking
- [ ] One hand on the rail, no extra fingers

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.08]`.

### Shot 1, she leads them in: clip (4 credits)

Save as `cutscenes/a4_for_the_free_skies/shots/shot_01.mp4`. Needs `shot_01.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'Slow push in. The small red and cream airship flies steadily to the right, and the three behind her keep up. The huge warship on the left turns slowly, bringing her cannons round to point at the small ship. Clouds stream past. Lightning flickers once. Keep the inked comic look and the dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed unless this prompt asks for clenched teeth. No grins.' --start-image cutscenes/a4_for_the_free_skies/stills/shot_01.png --wait --wait-timeout 20m
```

- [ ] The small ship flies right the whole time and nothing changes size suddenly
- [ ] No guns fire yet

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.08]`.

**Stop here.** Build the movie and review it before paying for any retake.

## Finish

1. `python3 tools/cutscene.py build a4_for_the_free_skies`, then look at `out/sheet.png` and `out/joins.png`. Fix every FAIL line.
2. Ask the user to watch it with sound. You can't hear it.
3. Only when the user asks for it in the game, follow step 7 of `CLAUDE.md` and these notes:

   - Phase: mission `a4_final`, "For the Free Skies". Add `"movie": "a4_for_the_free_skies"` to it in `campaign_content.json`.
   - After a movie the game still plays the phase's in-engine shots and `lines` (`CampaignScreens.ContinueAfterMovie`), so remove its `shots` and set `"lines": []`, or the scene plays twice. Keep a copy of the shots outside `Resources` first.
   - `script.md` is written from those lines, so they will drop out of it. Ask the user whether `gen_story_docs.py` should learn to print movie lines first.
   - The captain wears his prologue outfit and his ship is never shown, because players choose both in the game.
   - The next phase is the sky battle with the Gale, with its own song. The movie's theme fades out just before it.
   - Run `python3 tools/gen_story_docs.py` in the Unity project, then `unity-clone-test --filter CutsceneTests`.
