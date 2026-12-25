# Style bible

Read this before writing any prompt. The game's comic portraits are the target look.

## Look

- Bold ink comic linework, dark navy outlines, three flat tone bands, halftone dots in the shadows.
- Not painterly, not photoreal, not glossy 3D.
- Match the time of day in the game's own version of the scene. "The Mutiny" is at sunset: peach-gold sky, pink cloud sea.
- Night: cobalt and indigo skies, silver-blue moonlit rims, cyan Lift-Stone glow.
- Warm contrast: amber lanterns and searchlights, gold bullion light, crimson runners and banners.
- Faction colour: Armada blue, white and gold. Syndicate silk and velvet. Scrap-Winds rust and soot.

`pipeline.json` appends the style text to every prompt. Change the look there, not shot by shot.

## Camera

- 16:9, slow and deliberate. One camera move per shot.
- Alternate shot sizes: wide to place us, medium for action, close-up for the turn.
- Keep each character on the same side of the screen through a scene.
- Hold the last half second of each shot so the cut has room.

## Acting

- Serious and tense, never childish or whimsical. A small smirk is the most a face does; no wide grins and no teeth.
- Video models turn "grin" or "smile" into a big cartoon smile. Write "the faintest smirk, mouth closed" or don't mention a smile.

## Screen-safe area (1280x720)

- Bottom right 140x65 px: the game's Skip button sits here from 1.5 s on. Nothing important goes there.
- Bottom 155 px: dialogue box. Keep faces, hands and props above it in shots with dialogue.

## Characters

Portraits show head and shoulders only. For the rest of the outfit, use the game's 3D models: `python3 tools/model_refs.py <Name>`
renders a character front, three-quarter and back into `models/`, free. Put the body in the storyboard panel under the portrait
(`p_mutiny_betrayal/board/draw.py` is an example) and describe it in `still`. Where they differ, the portrait wins above the chest,
and a finished movie wins over both.

If that isn't enough, make one approved full-body reference sheet and save it as `characters/<Name>.png`, using the portrait's name (`Morrow`,
`CassianPirate`, `CassianAdmiral`). The tool then uses it in place of the portrait.

| Name | Fixed details |
|---|---|
| Vane | Tall, broad-shouldered, natural adult proportions. Rugged face, stubble, shaggy dark brown hair over a red headband tied at the back. Long dark navy coat-shirt, sleeves rolled to the elbow, cream shirt, one brown strap across the chest, wide belt with pouches and rope, cuffed brown knee boots. Match `characters/CaptainHeist.png`, from the finished prologue movie. Never use his 3D model's proportions |
| Morrow | Black tricorne with gold trim, round brass goggles, green coat with gold embroidery, white lace cravat |
| CassianPirate | Grey hair and full beard, scar over one eye, crimson tricorne with a white plume, weathered crimson coat |
| CassianAdmiral | Slicked-back grey hair, short goatee, scar over the eye at the left of the picture (never mirror him), white and blue Armada coat, gold neck plate, rope epaulettes and medals, crimson cape, no hat |
| CassianUnleashed | The same man after the harness: long wild grey hair with bright blue streaks, forked raw red scar over the eye at the left of the picture (never mirror him), clenched teeth, short grey goatee, white coat with blue lapels, gold scrollwork on the collar, no cape, no hat. Two curved silver and gold swords |
| Mirren | Wild red curls, brass goggles on her forehead, freckles and soot, cream shirt, brown leather vest |
| Tobin | Blue brimmed storm hat tied under the chin, white moustache, cream cable-knit sweater |
| Odessa | Dark skin, grey hair pinned up, brass goggles on her forehead, oil-stained overalls, coiled rope on her shoulder |
| Krag | Swept-back red hair, long braided red beard with metal rings, black eyepatch at the left of the picture (never mirror him), spiked dark iron shoulder plates, crossed brown straps |
| CaptainRia | Lean, about thirty. Short, messy black hair, shaved close over the ear at the left of the picture (never mirror her), round brass goggles on her forehead, brown eyes, freckles, small scar on her chin, brown leather flying vest with a high buckled collar, cream shirt. Her portrait grins: use `a4_for_the_free_skies/board/art/RiaSet.png` for a serious face |
| Lyra | Very long, wavy dark brown hair, partly pinned up with pearls, tall gold filigree tiara with green stones and fine chains across her forehead, brown eyes, high white and gold collar, gold necklace with a green stone, emerald mantle over a white and gold gown |
| LyraTempest | Mid-twenties, warm tan skin, dark brown eyes, expressive dark brows, thick wavy dark-brown hair in a high ponytail streaming in the wind. Brown leather aviator cap with chin flaps, brass wind goggles with pale cyan lenses pushed up on her forehead, pale sky-blue scarf trailing over her shoulder, cropped navy-blue flight jacket with brass buttons over a white shirt, dark belt, dark navy trousers, tall brown sky-boots with pale cyan cross-laces, dark brown gloves, and an old twisted cord with four fat knots on her left wrist. Match `T_Portrait_LyraTempest_HQ.png` above the chest and `bible/models/LyraTempest.png` for the outfit |
| JunoTack | Sturdy, practical woman in her thirties, dark brown skin, brown eyes, cropped tightly curled black hair behind a thin rolled teal-slate bandana knotted at the back, small brass stud earrings. Sleeveless tan-ochre rigger's vest over bare muscular arms with pale cloth forearm wraps, teal-slate neckerchief, teal-slate climbing harness over both shoulders (crossed behind) to a heavy iron carabiner ring at the front and thigh loops, thick coiled cream rope slung from her left shoulder to her right hip, dark trousers with a teal left-knee patch, belt with tools on her left hip, laced brown work boots. Match `bible/models/JunoTack.png`; never use CaptainRia's portrait |
| Emperor | About sixty-five. Short silver hair, neat white beard and moustache, pale grey eyes, lined face. Gold laurel crown with small gears, ivory robe with a high gold-embroidered collar, gold clasp with a cyan stone, long ivory cape lined in gold, gold gloves and boots. Calm and cold, never shouting |
| EmperorAscendant | The same man after the Prime Core. Long silver hair streaked with cyan, streaming up and back, solid gold eyes, thin cracks of light on his forehead, ivory and gold plate armour with round gears, broken rings of cyan crystal floating behind him. Still calm: pain is Cassian's version |
| Rachit | About thirty-five, brown skin, messy black hair, short black beard, brass goggles with amber lenses on his forehead, crimson coat with gold scrollwork, glass light tube on his back at the right of the picture (never mirror him). His portrait has a hand on his chin: use `a5_prime_lift_core/board/art/RachitStop.png` without it |

Add a row when a character first appears. Take details from the portrait, not from memory.

In the heist, Morrow carries no visible weapon. If he needs one, use a small revolver or knives, never a musket.

The demo gave us two more references: `HeistPair` (both men's full costumes; the First Mate left, Morrow right) and `KeyGuard`.

## Locations

Save approved location stills as `locations/<Name>.png` and list them in a shot's `refs`.

`GaleDeck`, `GaleBurning`, `LiftCoreChamber`, `SovereignGale` and `ArmadaFrigate` are pictures of the game's 3D models. They set layout
and shape only, so say that in the prompt. Replace each with an approved comic-style still when there is one.

`SkyVault`, `VaultAlcove`, `VaultDoor` and `VaultInterior` come from the owner's demo, `heist.mp4`. `LiftCore` is the game's model.
