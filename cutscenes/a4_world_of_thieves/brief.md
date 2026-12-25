# A World of Thieves

- **Story in one line:** Beaten at last, Cassian tells the captain that everyone in the sky is a thief, and asks him to stop the biggest one.
- **Plays:** Act IV, mission `a4_final`, phase "A World of Thieves". Before it: the second fight, against transformed Cassian. After it: "The Valves", where the Gale starts to fall and the player makes a choice.
- **Length:** 59 seconds, 13 shots
- **Cast:** Cassian (`CassianUnleashed`), the captain (`Vane`, labelled "Captain")
- **Place and light:** the Lift-Core chamber of the Sovereign Gale. The cracked cyan crystal is dimmer than in The Price of Power. One shot shows the whole sky.
- **Screen sides:** Cassian left, the captain right, in every shot, as in the War Room and The Price of Power.
- **Peak:** shot 11, at 0:43, when he asks the captain to finish it.
- **Final image:** the first shot again, and then the floor goes.
- **Threads:** the dial he turned so easily in The Price of Power is now stuck. The coat he sold them for. Ria, who was hit in For the Free Skies.

## Why this scene

It ends the story of the captain and Cassian, and gives the game its theme: "We are all thieves." The whole scene is faces, which is what Higgsfield does best and the game engine does worst. It also completes the set: War Room, For the Free Skies, The Price of Power, then this.

## Budget

Prices are Kling O3 at 1 credit a second and stills at 1.5. `SHOOT.md` has the checked price and every command, in order.

| Batch | What | Credits |
|---|---|---|
| 1. Look test | Stills 4, 1 and 2 | 4.5 |
| 2. The other stills | 10 first frames | 15 |
| 3. The sky, the plea and the answer | Clips 11, 4 and 12 | 19 |
| 4. The rest | Clips 9, 13, 1, 10, 7, 5 and 2 | 28 |
| Total, one take each | | 66.5 |

- Shots 3, 6 and 8 are free camera moves over their stills.
- **Tight version, 38.5 credits before retakes:** buy batches 1 to 3. Make the other shots from their stills with the free methods in `SHOOT.md`.
- **Cheapest version, 19.5 credits:** stills only. This scene is quiet enough for slow pushes over good pictures.

## Decided

The owner can still change any of these for free until batch 1.

- No voices. All speech is in dialogue boxes, and mouths stay closed.
- **Every line is the script's own, in order, and none are cut**, except one: "End his thievery, Vane." is "End his thievery, Captain." here, because players rename the captain. It is also the only time Cassian uses his title.
- The sky shot is new. It shows the layers he names while he names them: rust, the blue jetstream, then the Emperor's palace in the gold.
- Also new, with no words: the hand that can't turn the dial back, the captain's lowered eyes at "Every last one of us", and the captain kneeling to hear him.
- Cassian leans on a fallen piece of the brass ring in every shot. It isn't in the game. It gives his close-ups the same background each time.
- He has no cape and no swords on his back. The two swords lie on the deck.
- He doesn't die on screen, and nothing says he does. The game leaves that open too.
- **The captain wears his prologue outfit**, like the other movies.
- His burns are scars and soot. No blood.
- Never mirror Cassian or the captain. Cassian's scar is at the left of the picture.
- Same style as the other movies: rich ink and painted shading.
- English only. Dialogue is part of the picture, so each language would need its own movie file.

## Lessons from earlier movies, already applied

- One reference picture per still. Every panel has the real portraits in it.
- Stills start from `_ref` panels, which have no drawn cracks, lightning or smoke. The Price of Power showed that the model copies those as straight lines.
- Prompts say "We see only his back. Never turn him around", because Higgsfield turned the captain round in Krag shot 2.
- Hands do one simple thing per shot. The dial has no numbers, because video models garble them.
- Five stills are edits of earlier ones, so faces and rooms match.

## Pictures

`python3 board/draw.py` remakes all the panels for free, and `python3 board/draw.py --no-3d 4 7` only shots 4 and 7. `board/stage.py` renders the game's chamber, swords, slumped body and ships.

## Sound

Everything is in `audio/` and free: the game's own music and effects. `make_loops.sh` makes the longer background sounds and the `score_` copies of "The Sovereign Descends", the song the game plays here.

- The music opens up only for the sky shot, and stops dead at 21.2 on "We are all thieves." It stops again at 34.3 for the dial. It climbs when the captain stands.
- If the finished clips move, shift these cues: 0.55 `swords`, 21.2 (everything), 34.9 and 36.6 (dial), 56.9 `drop`.

## Takes

Log every paid job here, including rejected ones.

| Shot | Kind | Model | Job id | Credits | File | Verdict |
|---|---|---|---|---|---|---|
