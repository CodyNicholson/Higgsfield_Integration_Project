# The War Room: Cassian Lives

- **Story in one line:** The captain breaks into the Empire's highest prison to save the man who raised him, and finds him in an Admiral's coat, having sold them all.
- **Plays:** Act III, mission `a3_tartarus`, phase "The War Room". Before it: the fight through the dark cell block. After it: the War Room fight with two Warden Guards and their captain.
- **Length:** 73 seconds, 11 shots
- **Cast:** the captain (`Vane`, labelled "Captain"), Grand Admiral Cassian (`CassianAdmiral`), two guards. Mirren, Odessa and Tobin in one shot.
- **Place and light:** a warm, amber-lit war room inside Tartarus Aloft. Cassian has the gold light, the captain has cool shadow. Two shots leave the room: the Gale at night, and her hold, lit by the Lift-Core.
- **Screen sides:** Cassian and the guards left, the captain right, in every shot. That matches the in-engine scene. The captain is on the left in the Krag movie.
- **Peak:** the chair turns (about 0:07). The second peak is the silence at 0:43, when the captain asks how Cassian could trade his family away.
- **Final image:** the first shot's view again, with the chair empty, guards closing in and Cassian's back turned.
- **Threads:** Cassian's old pirate hat (on the table, looked at, left behind), cyan light (the crew's core, then his chest).

## Why this scene

It is the biggest twist in the story, it turns on faces, and it answers "The Mutiny", where Cassian stood calm in the blast and glanced at the hatch. The next best candidate is "The Price of Power" in Act IV, where Cassian transforms.

## Budget

Prices are Kling O3 at 1 credit a second and stills at 1.5. `SHOOT.md` has the checked price and every command, in order.

| Batch | What | Credits |
|---|---|---|
| 1. Look test | Last frame of 2, stills 3 and 7 | 4.5 |
| 2. The other stills | 9 first frames, 1 last frame | 15 |
| 3. The two reveals and the break | Clips 2, 9 and 8 | 23 |
| 4. The rest | Clips 7, 11, 4, 3 and 1 | 30 |
| Total, one take each | | 72.5 |

- Shots 5, 6 and 10 are free camera moves over their stills.
- **Tight version, 42.5 credits before retakes:** buy batches 1 to 3. Make shots 1, 3, 4, 7 and 11 from their stills with the free methods in `SHOOT.md`.

## Decided

The owner approved the storyboard and dialogue on 2026-12-23. Any of these can still change for free until batch 1.

- No voices. All speech is in dialogue boxes, and mouths stay closed.
- **Every line on screen is the script's own words, but some lines are cut short** so they can be read in time:
  - "You always did have good timing, Vane." loses the name, because players rename the captain.
  - Cut: "An admiral's coat suits me better than irons." The picture says it.
  - Cut: "Odessa always was good with a core."
- Cassian's lines about the trade and about Morrow were rewritten on 2026-12-23, in the movie and the game. "My imprisonment was... greatly exaggerated." stops typing for 1.4 s after "was...". The new lines: "I traded the crew and the Gale for a comfortable seat at the Emperor's table. Even a mutiny needs a captain. Morrow had his." Don't let him say he wrote Morrow's mutiny line; Morrow reveals that in Act IV.
- The captain's lines at 0:43 were rewritten the same day, in both: "The crew trusted you, Cassian. We were a family. How could you trade us for gold and a title?" They replace the prison barge and "irons again" lines.
- Cassian's harness speech was rewritten the same day, in both. The harness is the Empire's new weapon, he offers the captain a place ("So climb with me. Join the Empire while it's still asking."), and the captain answers "I'd rather fall." Act V's "The Same Offer" now echoes it.
- Two things are new to the movie, and both show what a line already says: the wrecked Gale hauled up in chains, and the crew chained round her Lift-Core.
- Cassian's hidden entrance (a chair turned away) is new. In the game he sits facing the door.
- Cassian's old crimson hat on the table is new. It gives players a clue before the chair turns.
- Cassian wears no hat, as in his portrait. His face and coat come from the portrait; the crimson cape comes from his 3D model (`bible/models/CassianAdmiral.png`).
- Never mirror Cassian or the captain. Cassian's scar is at the left of the picture. The captain's strap and headband knot have sides too.
- The captain looks as he does in the prologue movie. His face comes from heist shot 8, where he already faces left. His back comes from the Krag movie's shot 2.
- The harness glows but doesn't change Cassian yet. His transformation belongs to Act IV.
- Nobody is hurt, because the fight that follows starts fresh.
- Same style as the mutiny and Krag movies: rich ink and painted shading.
- English only. Dialogue is part of the picture, so each language would need its own movie file.

## Lessons from earlier movies, already applied

- One reference picture per still. Every panel has the real portraits in it.
- Matching pictures are edits of each other: shot 2's two frames, shot 9's two frames, shots 1 and 11, and shots 8 and 10.
- Prompts say "We see only his back. Never turn him around", because Higgsfield turned the captain round in Krag shot 2.
- Mirren and Tobin smile in their portraits, so their prompt and checks say mouths closed.
- Hands do one simple thing per shot.
- Faces, the core and the hat sit above the dialogue box where they matter.

## Pictures

`python3 board/draw.py` remakes all 22 panels for free. `board/stage.py` renders the game's War Room, guards and ships. `board/captain.py` makes the captain's face and the hat.

## Sound

Everything is in `audio/` and free: the game's own music and effects, plus the wind from the Krag movie. `make_loops.sh` makes the engine and core hums. Cassian's theme starts as the chair turns, stops for the captain's line at 0:43, and returns for the last shot. If the finished clip of shot 2 turns the chair at another moment, move the cues at 5.5, 6.75 and 7.0. For shot 9, move 53.6 and 54.5.

## Takes

Log every paid job here, including rejected ones.

| Shot | Kind | Model | Job id | Credits | File | Verdict |
|---|---|---|---|---|---|---|
