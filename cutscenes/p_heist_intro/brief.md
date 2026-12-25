# The Cloud-Break Heist

- **Story in one line:** Two friends rob the Empire's bank by night, and the one who keeps saving the other sets off the alarm.
- **Plays:** first thing in the campaign: mission `p_heist`, phase "Cracking the Sky Vault". In the game since 2026-12-22, in place of the 58-second Blender movie (kept in `Cinematics_Project/scenes/prologue_heist/out/`). After it, the game shows the two men at the vault door: "Those borrowed keys opened her like butter".
- **Length:** 60.1 seconds, 13 shots
- **Cast:** the First Mate (`Vane`), Morrow, a sleeping guard, two patrol guards.
- **Place and light:** the Sky Vault over Cloud-Break, at night. Blue moonlight outside, amber lanterns in the guard room, cyan runes on the door, gold inside, then red.
- **Screen sides:** the First Mate is always left and Morrow always right. The patrol leaves to the right; the men head left.
- **Peak:** Morrow catches the falling musket (falls from 0:28, caught at 0:32).
- **Final image:** the vault's lamp turns red behind their backs.
- **Threads:** the lantern, the keys, and Morrow saving the First Mate twice. That friendship is what his betrayal breaks in the mutiny.

## What gets better

| Your demo | This version |
|---|---|
| Eight shots of exactly 4 seconds | 13 shots, from 3.5 to 5 seconds, paced by the action |
| Hard cuts between unrelated frames | Every join planned: matching movement, sound or light |
| Rope scene looks painted, the rest looks inked | One inked style, matching the game's portraits |
| The two men swap sides in the guard room | First Mate left, Morrow right, all the way through |
| Morrow's goggles move from his hat to his eyes | Always on his eyes |
| The key changes size, and the runes turn from cyan to green | One key, cyan runes |
| The vault door hinges on the left, then on the right | Hinged on the left when seen from the hall |
| They hide in plain view and nothing goes wrong | A near miss with the patrol, and a falling musket |
| Gold only | Gold and Lift-Cores |
| No dialogue | Dialogue boxes styled like the game's |
| Ends on their backs | Shows their faces, then ends on a hook |

## Assumptions

- Shots are made one at a time and cut together here.
- Your demo's frames are used as references for costumes, the island, the guard room, the door and the gold.
- Music and sound effects are borrowed from the Blender version, plus a few game effects. No credits needed.
- Dialogue boxes are added by the build, not baked into the clips. Rewording or removing them later is free.

## Budget

The storyboard was approved on 22 December 2026. This plan fits it into the 80 credits left this month.

| Step | Credits | Left |
|---|---|---|
| 1. First 13 stills: done, 8 kept | 19.5 | 60.5 |
| 2. Second tries at 5 stills: done, all kept (shots 2, 3, 4, 7 and 8) | 7.5 | 53 |
| 3. One test clip, shot 8: done, faces hold up well | 5 | 48 |
| 4. Shot 4 clip: done, about half of it usable | 5 | 43 |
| 5. Shot 2 still redrawn: done | 1.5 | 41.5 |
| 6. The other 5 clips, shots 2, 3, 6, 9 and 12: done, 4 used after repairs | 23 | 18.5 |
| 7. Retakes. Anything left animates shot 1 (5 credits) | up to 18.5 | 0 |

- **Free:** shots 5, 10 and 11 come from the owner's demo. Shot 5 is mirrored with a slow push. Shot 10 has its green runes recoloured cyan and fades into gold light.
- **Animated here:** shot 7. The musket and hand were cut out of its two stills and moved by hand, so it needs no paid clip. The parts and scripts are in `shots/shot_07_parts/`.
- **Stills only:** shot 1 is a slow push over one still. Shot 13 switches between two stills, amber lamp then red.
- **Cheaper clips:** Kling O3 (`budget`) at 1 credit a second instead of 1.5. If the test clip isn't good enough, stop and ask before going on.
- **Cheaper stills:** 1k instead of 2k. That is still larger than the 720p movie.

## Decided

- The storyboard was approved with its suggestions: the box says "First Mate", and Morrow trips the alarm by accident.
- Shot 3: Morrow says "In and out. Nobody gets hurt." The First Mate only nods; his "Show time." was cut.
- Nobody speaks at the vault door. Morrow's line there was cut as unnecessary.
- Shot 8: Morrow says "That's twice I've saved you tonight." The first time is shot 4, when he hauls the First Mate back from the patrol by the shoulder. That grab must be easy to see.
- The musket is the sleeping guard's. Morrow catches it and leans it back against the desk. He carries no big gun, because they are sneaking in; a small revolver or knives if he ever needs a weapon.
- Shot 4: two guards walk down the street behind the column, towards the men. The First Mate leads and is about to look out when Morrow, right behind him, grabs his shoulder, twists and hauls him backwards behind the column. The hand stays on the shoulder and never crosses his body. The guards go by without seeing them. This is the first time Morrow saves him. The pull is a paid clip; `shots/shot_04_parts/pull/animate.py` adds the creep, the hand coming up, the night light and the guards from the owner's demo, and reins in the First Mate's far arm. Kept older versions: `shot_04_cutout_arm.mp4` (Morrow's arm passed through him) and `shot_04_guards_in_front.mp4` (guards walked right in front of them).
- Shot 11: the First Mate looked wrong in the generated still (rounder face, long coat, red sash, no gloves). Replaced with the walk into the vault from the owner's demo, slowed to 5 seconds, so both men match the other shots and shot 13's room. We now see them from behind. The old still is kept as `stills/shot_11_v1.png`, and the script is in `shots/shot_11_parts/`.
- The First Mate's outfit is the same in every shot: short navy jacket with rolled sleeves, plain white open-necked shirt (no laces), brown fingerless gloves. Shot 2 was redrawn for this. In shot 4 the shirt was repainted by `shots/shot_04_parts/shirt.py`; the old version is `shots/shot_04_laced_shirt.mp4`.
- Shot 7: the musket falls slowly over 3.75 seconds, almost stops above the stone, then Morrow catches it. The music gives way to a heartbeat and a rising drone (`musket_tension.wav`, made here).
- Shot 2: the clip lost Morrow's hat, so the slide is made from the approved still instead (`shots/shot_02_parts/slide.py`). Both men slide down, stop hard and hang while the searchlight passes under their boots.
- Shot 6: the First Mate freezes when he sees the musket tip. In the clip he grabbed it himself, which would spoil Morrow's catch in shot 7.
- Shot 9: the First Mate turns the key once, in one strong, slow motion of about 2 seconds, then holds it. The keyhole turns with the key. No back-and-forth twisting.
- Shot 9: when the key turns, eight gears start to roll as solid wheels. Gears that touch turn opposite ways, at speeds set by their teeth. The runes stay still and brighten.
- Shot 12: starts with Morrow's hands already on the Lift-Core, and ends before the clip's big light burst.
- Tone: serious and tense. A small smirk at most, never a wide grin.
- The owner asked for this movie to open the game, so it replaced the Blender one. Do not run `sync_to_unity.py prologue_heist` in `Cinematics_Project`: it would put the old movie back.
- Done 2026-12-22: the in-game scene after the movie opens with the alarm sounding, and Morrow blames the Lift-Core's pressure plate.

## Takes

Log every paid job here, including rejected ones.

| Shot | Kind | Model | Job id | Credits | File | Verdict |
|---|---|---|---|---|---|---|
| 3 | Still | nano_banana_flash | `b4266b89-8b41-4af2-b337-2bc762313d6e` | 1.5 | shot_03_reject1.png | Rejected: flat, bright style that clashes with the demo shots |
| 6 | Still | nano_banana_flash | `02d9fe1a-8e7f-451f-834d-ccab55fb5cac` | 1.5 | shot_06.png | Good |
| 8 | Still | nano_banana_flash | `57ef3ef5-1e18-4f18-b742-147576ec58e6` | 1.5 | shot_08_reject1.png | Rejected: wrong guard and faces, Morrow posed with the musket |
| 2 | Still | nano_banana_flash | `8e02c7ff-5e03-49c9-a724-5401f8cce521` | 1.5 | shot_02_reject1.png | Rejected: Morrow drawn twice, hats swapped |
| 4 | Still | nano_banana_flash | `14b4721a-f4aa-4e36-a5d9-7e27208fd978` | 1.5 | shot_04_reject1.png | Rejected: lantern in the First Mate's hand, guards face left, two pairs of goggles |
| 9 | Still | nano_banana_flash | `187da314-47a1-4447-a375-f556302337ca` | 1.5 | shot_09.png | Good |
| 12 | Still | nano_banana_flash | `aab7777c-f1d0-492c-b83c-33fd8d95df84` | 1.5 | shot_12.png | Good |
| 7 | Still | nano_banana_flash | `7e95b7aa-9701-4b97-8caf-dd00bd25d129` | 1.5 | shot_07_reject1.png | Rejected: two hands, already holding the musket |
| 1 | Still | nano_banana_flash | `816b2c68-0c7f-40a6-8af4-9b84fdcbf0de` | 1.5 | shot_01.png | Good |
| 11 | Still | nano_banana_flash | `310d07b7-3585-4a25-a66e-56fa33b07dc8` | 1.5 | shot_11_v1.png | Not used. The First Mate's face, coat and gloves don't match the other shots |
| 13 | Still | nano_banana_flash | `d1a10fc0-46ca-4d2c-8cec-93bfa027e536` | 1.5 | shot_13.png | Good |
| 7 end | Still | nano_banana_flash | `01d72228-057a-4f95-ac39-57890ae52f20` | 1.5 | shot_07_end.png | Good. Small slip: plain glove cuff, no lace or gold trim |
| 13 end | Still | nano_banana_flash | `9b438cae-0980-4e91-9c67-63fad886b1a6` | 1.5 | shot_13_end.png | Good. Background blur restored by hand; original is shot_13_end_raw.png |
| 2 | Still | nano_banana_flash | `3258f712-8448-4eb5-9441-d33f90c9520f` | 1.5 | shot_02.png | Usable. Searchlight and full moon redone by hand; original is shot_02_raw.png. The First Mate's arm hides half his face and his gloves are missing |
| 3 | Still | nano_banana_flash | `1bf62f68-e1c0-4203-b3b3-0e225c0dca87` | 1.5 | shot_03.png | Good |
| 4 | Still | nano_banana_flash | `979d8999-49df-4b5a-9473-ad47d801e43f` | 1.5 | shot_04.png | Good. Morrow's missing hat put back by hand from the reference picture; original is shot_04_raw.png |
| 7 | Still | nano_banana_flash | `48441996-48d7-49ac-af2a-3864d7ac95dc` | 1.5 | shot_07.png | Good |
| 8 | Still | nano_banana_flash | `a44963d7-97d8-484a-8596-e3a4eba5f7cd` | 1.5 | shot_08.png | Good. Smoke on the musket painted out by hand; original is shot_08_raw.png |
| 8 | Clip | kling_o3_flf | `77679640-8909-4de8-88f8-2fc41d4f1db3` | 5 | shot_08.mp4 | Good. Faces, costumes and outlines hold. A stray second hand took the musket from 2.1 s, so the gloved hand was held in place by hand-made masking; original is shot_08_raw.mp4. Morrow keeps hold of the musket instead of letting go. The owner found the grins too wide, so the faces now stop before them, with a slow push-in added; the version with grins is shot_08_grins.mp4 |
| 4 | Clip | kling_o3_flf | `773d4a67-0e98-4c0d-afd2-4c64cd680bfa` | 5 | shot_04.mp4 | Partly used. The First Mate went back to the wall before the grab, and the grab grew a third arm. Kept his startled face and the breathing after he is pinned; the lean and the pull are made by hand in shot_04_parts, and the guards come from the owner's demo. Original is shot_04_raw.mp4, all-cut-out version is shot_04_cutout.mp4 |
| 2 | Still | nano_banana_flash | `5c94a533-5d45-4572-9679-6ed7702050ef` | 1.5 | shot_02.png | Good. Short jacket, rolled sleeves and fingerless gloves, everything else unchanged. The first version is `shot_02_v1.png` |
| 2 | Clip | kling_o3_flf | `f2e16253-666e-4270-8143-cf63da6b0679` | 4 | shot_02_raw.mp4 | Not used. Morrow's hat turns into something like a white wig and both men shrink. shot_02.mp4 is animated from the still instead |
| 3 | Clip | kling_o3_flf | `d50bb822-85ee-44b6-8b56-32b838f3992c` | 5 | shot_03.mp4 | Good acting. Long coat tails on the First Mate painted out, a gold badge on Morrow's hat toned down, and the torn cloth above cropped away, by shot_03_parts/fix.py, then smoothed by smooth.sh. Original is shot_03_raw.mp4 |
| 6 | Clip | kling_o3_flf | `e4b2800e-a70d-4233-82fe-83a8422673f0` | 4 | shot_06.mp4 | Good until 3.6 s, then he grabs the musket. The end is replaced: he freezes and the musket tips, by shot_06_parts/tip.py. Original is shot_06_raw.mp4 |
| 9 | Clip | kling_o3_flf | `7aa430b8-910e-454b-a45f-5b04697813c6` | 5 | shot_09.mp4 | Good men, but the gears changed shape. Only the first 2.3 s is used, slowed to fit, the gears are redone by `shots/shot_09_parts/gears.py`, and the key turn by `inbetween.py` and `turn.py` in the same folder. Original is shot_09_raw.mp4; older versions are shot_09_soft_gears.mp4 and shot_09_many_twists.mp4 |
| 12 | Clip | kling_o3_flf | `5748e75e-1ebf-4b2f-bc18-3f7001749725` | 5 | shot_12.mp4 | Good in the middle. His hands appeared out of nowhere at the start and a light burst covered his goggles at the end, so only 1.9 to 4 s is used, slowed to fit, with a slow push. Original is shot_12_raw.mp4 |
| 4 grab | Still | nano_banana_flash | `97512352-bfe3-4714-9247-0cfb74573dcb` | 1.5 | shot_04_grab.png | Good. New staging: Morrow is behind the First Mate and grips his shoulder. Old shadow cleaned off the column by hand; original is shot_04_grab_raw.png |
| 4 pulled | Still | nano_banana_flash | `3922139c-cfd5-4a48-8908-61afa1a62ca7` | 1.5 | shot_04_pulled.png | Good pose, but the First Mate had hardly moved back. Both men moved left behind the column, the belt chain and bare fingertips restored by hand (`shots/shot_04_parts/pull/fix.py`); original is shot_04_pulled_raw.png |
| 4 pull | Clip | kling_o3_flf | `3f6e149e-af85-493d-8ec8-5570c8ea2687` | 5 | shot_04_pull_raw.mp4 | Good. The hand stays on his shoulder and both bodies move with the pull. The first second is not used (Morrow's mouth moves). His far arm reached into the street, so it is reined in by `shots/shot_04_parts/pull/animate.py`, which makes shot_04.mp4 |
