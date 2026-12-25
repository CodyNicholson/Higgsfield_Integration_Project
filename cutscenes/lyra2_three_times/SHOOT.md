# Shoot sheet: Three Times

Written by `python3 tools/ready.py lyra2_three_times` on 2026-12-25. Don't edit it by hand: change `cutscene.json` and run that again.

- **Movie:** 13 shots, 43 seconds
- **Left to make:** 23 paid jobs, 55.5 credits for one take each. Allow about 75 with retakes
- **Storyboard:** approved 2026-12-25

## Before you start

1. Run `python3 tools/ready.py lyra2_three_times` again. It catches script lines, prices and files that changed while this waited.
2. Run `higgsfield workspace status` for the balance, and only start a batch it covers.
3. Show the user the batch below, with its price, and wait for a yes. One yes covers one batch, one take each. Ask again for retakes.
4. Run every command from the project folder.

For each job: run the command, download the result to the file named, open it, and go through its checks. Rename a rejected take, such as `shot_02_reject1.png`. Never delete one. Log every job in `brief.md`, good or bad.

## Batch 1: Look test (4.5 credits)

Confirm the two wrecked ships in the cyclone, Lyra Tempest at the rail with the grappling hook, and Juno Tack pinned under the fallen mast all match our style and character designs before spending more.

### Shot 1, two_wrecks: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_01.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the exact composition and which ship is on each side. Wide exterior shot in a roaring purple-indigo cyclone sky filled with swirling storm clouds. On the left, the battered wooden smuggler airship Freedom Runner lists gently under its single cream cigar balloon with an orange stripe; its tall mast is snapped off short, rigging dangling, one warm amber stern lantern glowing against the murk. On the right across a narrow gap of churning storm wind, the ruined survey ship Weather Eye drifts close: a broken-backed pale wood hull, a buckled skeletal balloon cage stripped to ragged blue and canvas ribbons streaming in the gale, and a huge brass-ringed glass eye glowing faintly cyan at the bow. Natural worn wood, frayed canvas, rain streaks cutting diagonally. Clean image, no text. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/board/shot_01_ref.png --wait --wait-timeout 20m
```

- [ ] Freedom Runner on the LEFT, Weather Eye on the RIGHT, clear narrow gap between them
- [ ] Freedom Runner mast is snapped short; Weather Eye balloon is a torn ribbed cage

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 2, on_the_rail: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_02.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the layout and pose while replacing the inset portrait with the character standing on the wooden rail. Medium shot from behind and slightly left on the intact starboard rail of the broken wooden airship in a dark purple-indigo cyclone. On the left-center, Lyra in her Tempest Aviator outfit stands braced on the red-painted wooden rail facing right toward the drifting wreck: mid-twenties, warm tan skin, thick wavy dark brown hair in a high ponytail streaming in the wind, brown leather aviator cap with brass goggles pushed up on her forehead, pale sky-blue scarf whipping back over her left shoulder, cropped navy-blue flight jacket, dark trousers, tall brown sky-boots. In her right hand she holds a four-pronged iron grappling hook. Coiled rope lies on the deck near her boots. Huge on the right across a narrow two-metre gap looms the wrecked Weather Eye'"'"'s aft deck, its wooden wheel, massive brass storm-horn, and streaming blue tattered balloon ribbons. No text, no borders. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/board/shot_02_ref.png --wait --wait-timeout 20m
```

- [ ] Lyra faces RIGHT on the rail, grappling hook clearly visible in her right hand
- [ ] Matches Tempest Aviator outfit (leather cap, goggles on forehead, blue scarf, navy jacket, ponytail)

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 7, under_the_mast: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_07.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the exact composition and replacing the inset character reference with the pinned woman'"'"'s face and outfit. Low, intimate deck-level shot on the wet wooden planks of the damaged airship inside a dark purple cyclone. Juno Tack lies pinned flat on her back across the open planks: sturdy woman in her thirties, dark brown skin, grimacing eyes looking upward toward the left-offscreen rail, mouth clenched closed, cropped tightly curled black hair behind a thin rolled teal-slate bandana, small brass earrings, sleeveless tan-ochre rigger'"'"'s vest, teal-slate climbing harness with heavy iron carabiner ring at her sternum, thick coiled cream rope slung across her chest, pale cloth forearm wraps. A massive splintered wooden mast wrapped in iron bands and bunched torn ochre sail cloth lies diagonally across the deck, crushing down squarely across her outstretched right forearm and pinning her arm to the planks. Coiled rope and storm debris lie near her boots. Keep her head, face, and chest clear of the mast. No blood, no text. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/board/shot_07_ref.png --wait --wait-timeout 20m
```

- [ ] Matches JunoTack design (dark skin, cropped curls, teal bandana, harness, cream rope sling, forearm wraps)
- [ ] Fallen mast lies clearly across her RIGHT forearm, NOT her head or chest
- [ ] No blood, mouth clenched closed

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Show the user all three pictures. Continue only if Lyra matches her Tempest portrait, Juno matches her harness/bandana model sheet, and the fallen mast clearly pins Juno's right forearm.

## Batch 2: Remaining stills (15 credits)

Finish every first frame. Three are edits of earlier stills so faces and ships stay locked: 5 from 2, 8 from 6, and 12 from 1.

### Shot 3, wheel_and_teacup: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_03.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the exact composition. Intimate close shot across the open aft deck of the wrecked Weather Eye inside a purple-indigo cyclone. Center-left sits an empty weathered red-painted wooden ship'"'"'s wheel with brass hub, lashed idle. Hanging cleanly by its ear handle from a curved brass J-hook on a small pale-wood cleat just above the wheel rim is a small white-and-cream enamel teacup with a thin dark blue band and gold rim—miraculously still hanging intact on its hook, tilted naturally against the wind. Large in the right foreground looms the weathered bell of the brass storm-horn. On the left sweeps a tattered dark blue sail ribbon. Fine rain, worn wet wood grain, subtle cyan-violet storm light catching the porcelain cup and brass hook. No people, no text. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/board/shot_03_ref.png --wait --wait-timeout 20m
```

- [ ] Empty ship wheel clearly readable, teacup hanging by its handle from a brass hook (not floating)
- [ ] Brass storm-horn bell visible on the right; no people, no text

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 4, first_call_and_reach: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_04.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the exact composition and replacing the inset portrait with the character'"'"'s face and outfit. Low three-quarter shot on the starboard rail of the battered wooden airship inside the dark purple cyclone. On the left, Lyra in her Tempest Aviator outfit leans dangerously far out over the red wooden rail toward the right: warm tan skin, focused brown eyes locked rightward, mouth closed, brown leather aviator cap with brass goggles pushed up on her forehead, wavy dark brown ponytail and pale sky-blue scarf streaming violently backward, cropped navy-blue flight jacket over white shirt. Her arm stretches full length rightward across the empty storm gap, gloved fingers millimetres from brushing a streaming tattered dark-blue sail ribbon hanging off the bare skeletal wooden cage of the wrecked Weather Eye on the right. Rain streaks across the wind. Keep Lyra'"'"'s face above the bottom 160 px dialogue area. No text. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/board/shot_04_ref.png --wait --wait-timeout 20m
```

- [ ] Lyra LEFT reaching RIGHT toward the wreck's tattered sail ribbon
- [ ] Face clear above bottom 155 px dialogue box; mouth closed

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 5, second_call_one_throw: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_05.png`. Needs `shot_02.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. Keep the exact same ship deck, the wrecked Weather Eye on the right, the storm sky, and Lyra in the exact same Tempest Aviator outfit on the left rail. Now shift slightly tighter over her left shoulder as she draws her right arm high and back, cocking the four-pronged iron grappling hook above her shoulder ready to throw rightward across the narrow gap onto the Weather Eye'"'"'s rail. Her chin is slightly lifted, jaw clenched, eyes locked straight ahead on the wreck. Mouth closed. Keep her face and raised hand clear above the bottom 160 px dialogue area. No text. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/stills/shot_02.png --wait --wait-timeout 20m
```

- [ ] Same Lyra and Weather Eye as shot 2; grappling hook cocked clearly high above her shoulder
- [ ] Clear of bottom dialogue box; mouth closed

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 6, lyra_please: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_06.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the composition and replacing the inset portrait with the character'"'"'s exact face and outfit. Tight close-up of Lyra Tempest facing rightward toward the wrecked ship just off-frame right, dark purple-indigo storm clouds swirling out of focus behind her. Warm tan skin, wide focused dark-brown eyes, dark arched brows, wind-blown strands of wavy dark brown hair framing her cheeks, brown leather aviator cap with brass goggles pushed up on her forehead, pale sky-blue scarf tucked at her neck, collar of cropped navy flight jacket. Her face is caught in intense stubborn resolve, mouth closed. Leave clear space under her chin above the bottom 160 px dialogue area. No text, no borders. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/board/shot_06_ref.png --wait --wait-timeout 20m
```

- [ ] Matches T_Portrait_LyraTempest_HQ.png closely, facing RIGHT, mouth closed
- [ ] Eyes and chin clearly above bottom 155 px dialogue box

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 8, one_second_too_long: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_08.png`. Needs `shot_06.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. Keep the exact same close-up framing, dark cyclone sky, lighting, and Lyra Tempest'"'"'s exact face, aviator cap, brass goggles, scarf, and navy jacket. Turn her eyes and head back rightward once more, agonizingly torn, staring one last second toward the wrecked ship off-frame right. Her jaw is tight, brows drawn painfully together, mouth closed. No text. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/stills/shot_06.png --wait --wait-timeout 20m
```

- [ ] Exact same Lyra as shot 6, looking RIGHT again with torn hesitation
- [ ] Mouth closed, brow tense, no tears streaming

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 9, drops_and_runs: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_09.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the exact composition. Wide deck-level action shot looking forward along the open wet wooden planks of the battered airship inside a dark purple cyclone. On the right, Lyra in her Tempest Aviator outfit drops off the rail in mid-sprint rushing forward toward the fallen mast, hair and pale sky-blue scarf streaming hard behind her; near the lower right edge by a thick coil of rope, a dropped four-pronged iron grappling hook lies discarded on the planks. Ahead on the left lies Juno Tack pinned underneath the diagonally fallen wooden mast with bunched ochre sail cloth. Beyond the intact starboard rail on the right, the ruined Weather Eye begins rising away into the storm clouds. Motion-charged, rain blowing diagonally. No text. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/board/shot_09_ref.png --wait --wait-timeout 20m
```

- [ ] Discarded grappling hook on deck near rope coil, Lyra sprinting urgently toward Juno pinned ahead

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 10, the_heave: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_10.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the exact composition and replacing both inset references with the two women. Low two-shot from slightly behind Lyra on the open wet waist deck inside the roaring cyclone. Center-foreground, Lyra in her Tempest Aviator outfit braces her boots wide on the planks, bending low with her shoulder and both hands wedged under the massive splintered wooden mast draped in bunched ochre sail cloth and iron bands. Behind the timber, Juno Tack (dark skin, cropped curls, teal bandana, tan vest, teal harness, cream rope sling, pale forearm wraps) lies trying to pull her pinned right forearm free. Dark purple storm clouds churn overhead. No blood, mouths closed, no text. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/board/shot_10_ref.png --wait --wait-timeout 20m
```

- [ ] Lyra bracing solidly under the fallen mast, Juno behind it matching her model sheet

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 11, into_the_dark: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_11.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the exact composition. Low dramatic upward angle across the wet bow deck of the battered airship, looking high into a towering dark purple-indigo cyclone vortex. In the lower-left foreground stand Lyra (Tempest Aviator outfit, bracing the lifted mast) and Juno (kneeling beside her clutching her hurt right forearm close to her chest), both small against the enormous storm. Above and to the right, climbing high into the black spiraling eye wall, drifts the ruined Weather Eye: broken-backed pale wood hull, skeletal balloon cage, ragged blue canvas streaming down, glowing cyan glass eye looking dimly back down. Rain whips upward in the updraft. No text. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/board/shot_11_ref.png --wait --wait-timeout 20m
```

- [ ] Lyra and Juno small in lower foreground, huge Weather Eye climbing high above them into dark vortex

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 12, thrown_out: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_12.png`. Needs `shot_01.png` first.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'Edit this image. Keep only the battered Freedom Runner on the left side—remove the Weather Eye completely. Rotate the camera wider and pull back slightly in the roaring dark purple-indigo cyclone cloud wall. The broken smuggler ship rolls hard sideways, listing steeply, its snapped mast stub glowing with faint wind-static, loose ropes whipping wildly as a massive fork of white lightning builds in the black cloud directly above its bow. No text. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/stills/shot_01.png --wait --wait-timeout 20m
```

- [ ] ONLY the broken Freedom Runner, Weather Eye completely gone

**If it fails twice:** change the prompt or the picture it starts from before paying again.

### Shot 13, clear_air: first frame (1.5 credits)

Save as `cutscenes/lyra2_three_times/stills/shot_13.png`.

```bash
higgsfield generate create nano_banana_flash --aspect_ratio 16:9 --resolution 1k --prompt 'This image is a rough collage that shows the layout. Redraw it as one finished, seamless picture, keeping the exact composition. Wide serene daylight exterior shot high above a gleaming sea of white cumulus clouds beneath a crisp bright blue sky. Floating alone center-frame is the battered wooden Freedom Runner: snapped mast stump, dangling ropes, scorched nose on its cream-and-orange cigar balloon, one tiny warm lantern hanging dark in daylight. Distant sunlit floating green sky-islands drift peacefully along the horizon. Bright clean golden-white sun from above, sharp dark ink outlines. No storm clouds, no text. Rich inked comic style: dark ink outlines of varying weight, painted shading with soft gradients and fine hatching, detailed worn textures, slightly muted colours, dramatic storm light, no halftone dots. No text, no borders, no logos.' --image-references cutscenes/lyra2_three_times/board/shot_13_ref.png --wait --wait-timeout 20m
```

- [ ] Bright clear blue sky and white clouds, battered Freedom Runner alone and damaged

**If it fails twice:** change the prompt or the picture it starts from before paying again.

**Stop here.** Run `python3 tools/cutscene.py build lyra2_three_times --animatic`. Shots 3, 7, and 8 are then complete as free camera pushes. Review every frame and join before paying for clips.

## Batch 3: Core hero beats (12 credits)

Animate the three shots that carry the emotional turn: the head-snap on Juno's plea, heaving the mast off Juno's arm, and the Weather Eye vanishing up into the dark.

### Shot 6, lyra_please: clip (4 credits)

Save as `cutscenes/lyra2_three_times/shots/shot_06.mp4`. Needs `shot_06.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'For the first two seconds Lyra stares rigidly to the right, blinking once, jaw tight, mouth closed. Then something breaks in her eyes: her brows lift slightly, her breath catches, and in the last second she whips her head sharply around to the left toward the deck behind her, ponytail flying after her. Camera locked. Keep the inked comic look and dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed. No grins.' --start-image cutscenes/lyra2_three_times/stills/shot_06.png --wait --wait-timeout 20m
```

- [ ] Holds forward gaze for ~2 s, then snaps head sharply LEFT only near the end
- [ ] Face never drifts or opens mouth to speak

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.09]`.

### Shot 10, the_heave: clip (3 credits)

Save as `cutscenes/lyra2_three_times/shots/shot_10.mp4`. Needs `shot_10.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'Lyra drives up through her legs with a violent heave, lifting the heavy wooden mast off the deck planks by a foot and tilting it upward toward the right. Timber splinters tremble and dust shakes loose. Juno immediately scrambles backward, pulling her bruised right arm clear from beneath the rising spar. Subtle impact shake on the heave. Keep the inked comic look and dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed. No grins.' --start-image cutscenes/lyra2_three_times/stills/shot_10.png --wait --wait-timeout 20m
```

- [ ] Mast physically lifts cleanly upward while Juno pulls her right arm clear; no melted hands

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.09]`.

### Shot 11, into_the_dark: clip (5 credits)

Save as `cutscenes/lyra2_three_times/shots/shot_11.mp4`. Needs `shot_11.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 5 --prompt 'The ruined Weather Eye rises steadily higher and shrinks into the dark spiraling purple storm clouds overhead until it is nearly swallowed by the murk. Lyra and Juno remain crouched low in the foreground, watching it go as wind and rain spiral upward around them. Slow slight tilt upward following the disappearing wreck. Keep the inked comic look and dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed. No grins.' --start-image cutscenes/lyra2_three_times/stills/shot_11.png --wait --wait-timeout 20m
```

- [ ] Weather Eye smoothly ascends and recedes into the storm without morphing

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1.08, 1]` pulling slowly away.

**Stop here.** Review start, middle, and end frames of each clip. Ask before paying for a third take on any shot.

## Batch 4: Remaining clips (24 credits)

Complete the rest of the sequence in order of dramatic impact. Use the listed free fallbacks if credits run short.

### Shot 1, two_wrecks: clip (3 credits)

Save as `cutscenes/lyra2_three_times/shots/shot_01.mp4`. Needs `shot_01.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'Both broken airships drift slowly closer side by side inside the churning purple cyclone clouds. Loose canvas ribbons and parted ropes whip rightward in the gale, and the warm amber stern lantern swings gently. Slow deliberate push in on the narrow gap between the two wrecks. Keep the inked comic look and dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed. No grins.' --start-image cutscenes/lyra2_three_times/stills/shot_01.png --wait --wait-timeout 20m
```

- [ ] Ships keep their shapes and drift slowly closer without merging

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.09]`.

### Shot 2, on_the_rail: clip (3 credits)

Save as `cutscenes/lyra2_three_times/shots/shot_02.mp4`. Needs `shot_02.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'Lyra braces her boots on the rail and shifts her weight slightly forward, knuckles tightening on the iron grappling hook. Her ponytail and sky-blue scarf whip violently backward in the gale. Huge tattered ribbons drift past on the right. Slow slight push in past her shoulder toward the wreck. Keep the inked comic look and dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed. No grins.' --start-image cutscenes/lyra2_three_times/stills/shot_02.png --wait --wait-timeout 20m
```

- [ ] Grappling hook stays solid with four iron prongs; scarf and ponytail blow naturally

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.07]`.

### Shot 4, first_call_and_reach: clip (4 credits)

Save as `cutscenes/lyra2_three_times/shots/shot_04.mp4`. Needs `shot_04.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'Lyra stretches her arm out further over the rail while wind tears at her scarf and ponytail. Her fingertips lightly brush the whipping tattered blue ribbon of the wreck. Her gaze never turns back to the left; her jaw stays set and mouth closed. Very slow push in along her outstretched arm. Keep the inked comic look and dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed. No grins.' --start-image cutscenes/lyra2_three_times/stills/shot_04.png --wait --wait-timeout 20m
```

- [ ] Hand has five natural fingers; she never looks back left

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.07]`.

### Shot 5, second_call_one_throw: clip (3 credits)

Save as `cutscenes/lyra2_three_times/shots/shot_05.mp4`. Needs `shot_05.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'Lyra pulls her elbow back an inch further, winding up for the throw while wind lashes her ponytail and scarf. Her forearm trembles with tension. The grappling hook catches a faint silver rim of storm light, poised over the gap. Slight handheld breathing. Keep the inked comic look and dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed. No grins.' --start-image cutscenes/lyra2_three_times/stills/shot_05.png --wait --wait-timeout 20m
```

- [ ] Hook stays rigid and never melts or duplicates; she holds back before throwing

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.08]`.

### Shot 9, drops_and_runs: clip (3 credits)

Save as `cutscenes/lyra2_three_times/shots/shot_09.mp4`. Needs `shot_09.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 3 --prompt 'Lyra sprints urgently across the wet deck planks toward Juno without looking back at the rising wreck, dropping fast to reach the fallen mast. Her scarf whips straight behind her. Beyond the rail, the ruined Weather Eye drifts higher into the dark clouds. Urgent slight tracking forward. Keep the inked comic look and dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed. No grins.' --start-image cutscenes/lyra2_three_times/stills/shot_09.png --wait --wait-timeout 20m
```

- [ ] Unbroken fast run with zero standing around; Weather Eye drifts higher beyond the rail

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.1]`.

### Shot 12, thrown_out: clip (4 credits)

Save as `cutscenes/lyra2_three_times/shots/shot_12.mp4`. Needs `shot_12.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'A blinding white bolt of lightning crashes down right across the storm wall behind the ship. Sparks burst briefly near the scorched balloon. The gale slams the battered Freedom Runner sideways and throws it violently toward the right in a steep rolling spin, rushing straight toward a blinding burst of white light that fills the frame at the end. Urgent handheld shake. Keep the inked comic look and dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed. No grins.' --start-image cutscenes/lyra2_three_times/stills/shot_12.png --wait --wait-timeout 20m
```

- [ ] Lightning strikes cleanly and the ship tumbles sideways into bright white light

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1, 1.18]` over Shot 12's still; Shot 13's white flash sells the cut.

### Shot 13, clear_air: clip (4 credits)

Save as `cutscenes/lyra2_three_times/shots/shot_13.mp4`. Needs `shot_13.png` first.

```bash
higgsfield generate create kling_o3_flf --aspect_ratio 16:9 --mode std --sound off --duration 4 --prompt 'Slowly and heavily, the battered Freedom Runner rolls back from a steep tilt toward almost level, drifting quietly forward through the calm sunlit cloud sea. Loose ropes sway gently down to rest. Distant clouds barely move. Very slow, peaceful pull back. Keep the inked comic look and dark outlines constant in every frame. One continuous shot. Serious, tense drama. Nobody speaks. Mouths stay closed. No grins.' --start-image cutscenes/lyra2_three_times/stills/shot_13.png --wait --wait-timeout 20m
```

- [ ] Ship settles smoothly toward level with calm, spent stillness

**If takes keep failing, or credits run out:** Free: `camera` tier with `"zoom": [1.08, 1]`.

**Stop here.** Build the final movie, inspect sheet.png and joins.png, and ask the user to watch and listen before exporting.

## Finish

1. `python3 tools/cutscene.py build lyra2_three_times`, then look at `out/sheet.png` and `out/joins.png`. Fix every FAIL line.
2. Ask the user to watch it with sound. You can't hear it.
3. Only when the user asks for it in the game, follow step 7 of `CLAUDE.md` and these notes:

   - Phase: Lyra's campaign (`Assets/Game/Resources/Campaigns/lyra.json`), mission `l2_reckoning`, phase 4 (`Three Times`).
   - Add `"movie": "lyra2_three_times"` to phase 4. Check `CampaignScreens.ContinueAfterMovie` before clearing `lines` so the three lines don't play twice.
   - Check total size of `Assets/StreamingAssets/Movies/` (Google Play APK budget) before running `export lyra2_three_times --write`.
   - Run `unity-clone-test --filter CutsceneTests` after landing.
