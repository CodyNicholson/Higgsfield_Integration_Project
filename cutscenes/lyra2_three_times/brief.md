# Three Times

- **Story in one line:** With her mother's wreck within arm's reach, Lyra hears Juno call three times, hesitates one second too long, then drops the hook to heave the mast off her friend's arm and loses the *Weather Eye* to the storm forever.
- **Plays:** Act II, mission `l2_reckoning` (*Dead Reckoning*), phase 4 *"Three Times"*. Before it: phase 3 (*Come Here*), ending on Juno's *"The mast! Lyra! Lyra!"*. After it: phase 5 (*The Pier*), where Juno leaves with her ruined arm.
- **Length:** 43 seconds, 13 shots
- **Cast:** Lyra (`LyraTempest`), Juno Tack (`JunoTack`)
- **Place and light:** the forward waist deck of the broken *Freedom Runner* inside a dark purple-indigo cyclone eye wall, drifting side by side with the ruined *Weather Eye*. Ends through a white lightning flash in calm, bright daylight sky.
- **Screen sides:** *Freedom Runner* and Lyra on the LEFT, *Weather Eye* on the RIGHT in every shot. Juno lies pinned behind Lyra on the open forward deck.
- **Peak:** shot 8 (one second too long) into shot 10 (heaving the mast off Juno's arm) as the horn starts fading.
- **Final image:** shot 13, the battered, mastless *Freedom Runner* rolling back toward level and drifting spent in calm blue daylight.
- **Threads:** Mistral's teacup still on its brass hook, the four-knot cord, Juno's ruined rigger's arm, the splinted mast that snaps in *Eye of the Cyclone*, and the exact three lines remembered in *The Fourth Knot* (Mission 11).

## Why this scene

In dialogue panels, Phase 4 is only three lines from Juno (*"Lyra."* / *"Lyra!"* / *"Lyra. Please."*). Without seeing the *Weather Eye* within touching distance, the teacup on its hook, the cocked grappling hook, Juno's pinned right arm, the one-second look back, and the wreck vanishing into the dark, neither the choice nor the fallout in *The Pier* and *The Fourth Knot* lands.

## Budget

Prices are Kling O3 (`kling_o3_flf`) at 1 credit a second (sound off) and stills (`nano_banana_flash` 1k) at 1.5 credits. `SHOOT.md` has every command in order.

| Batch | What | Credits |
|---|---|---|
| 1. Look test | Stills 1, 2, and 7 | 4.5 |
| 2. Remaining stills | Stills 3, 4, 5, 6, 8, 9, 10, 11, 12, and 13 | 15.0 |
| 3. Core hero beats | Clips 6 (4 s), 10 (3 s), and 11 (5 s) | 12.0 |
| 4. Remaining clips | Clips 1 (3 s), 2 (3 s), 4 (4 s), 5 (3 s), 9 (3 s), 12 (4 s*), and 13 (4 s) | 24.0 |
| **Total, one take each** | **13 stills + 10 clips (36 s)** | **55.5** |

*\*Shot 12 is 3 s on screen plus a 0.5 s transition tail under Shot 13's flash, so the CLI requests a 4 s clip.*

- Allow about **75 credits** with typical ~35% retakes.
- Shots 3, 7, and 8 are free camera pushes over their approved stills.
- **Tight version (31.5 credits before retakes):** Batches 1–3 only, with free camera pushes on the remaining stills.
- **Cheapest version (19.5 credits):** stills only with slow camera pushes.

## Decided

The owner can still change any of these for free until Batch 1.

- **Approved in-engine reference first (2026-12-25):** all 13 shots mirror the approved 43.0 s Unity staging (`make_three_times.py`).
- **No voices:** all speech is in dialogue boxes, and mouths stay closed.
- **Exact three lines from `lyra-act-2.md`:** `"Lyra."` / `"Lyra!"` / `"Lyra. Please."` — Juno's portrait uses `board/art/JunoBox.png` (from `SK_JunoTack`), never Ria's borrowed portrait.
- **Outfits:** Lyra wears her Act II **Tempest Aviator** look (`LyraTempest`), not the ivory gown or the Wind-Reader coat. Juno wears her `SK_JunoTack` rigger's harness, rope sling, teal bandana, and cloth forearm wraps.
- **Horn fade:** peaks up close across the gap (`-3 dB` in Shot 5), lingers in Shot 8 (`-5 dB`), and drops logarithmically across Shot 11 (`-11 dB → -21 dB → -31 dB`) into the storm wind.
- **Ending:** stops when the ship reaches clear daylight air, before Phase 5 (*The Pier*).
- **Style:** rich inked comic style matching the other prepared Higgsfield cutscenes.
- **Zero credits spent** during preparation.

## Open questions

None — ready for storyboard review and credit approval.

## Paid jobs log

*(None yet — no credits have been spent.)*

## Pictures

`python3 board/draw.py` regenerates every storyboard panel, layout collage (`_ref.png`), and `board/art/JunoBox.png` for free from the saved Unity plates in `board/plates/`.
