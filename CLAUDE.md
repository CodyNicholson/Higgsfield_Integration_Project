# Ransom Skies Cutscene Studio

This project makes the animated cutscenes for *Airships: Ransom Skies*, a landscape Android game built in Unity 6.
Higgsfield generates the stills and clips. `tools/cutscene.py` turns them into an MP4 the game can play.

The game lives in `../Ransom_Skies_Unity_Project/`, next to this folder. Treat it as read-only, except for the hand-off in step 7.

## Rules

- **Credits are real money.** Before any paid job, show the shot, the model and the price, and wait for a yes. One yes
  covers only the jobs listed. Generate one take at a time.
- **Use the `higgsfield` CLI for paid jobs**, not the Higgsfield connector. `.claude/settings.json` makes the CLI ask first.
- **Stills before video.** Get a shot's still approved before animating it. A still costs about 1.5 credits, a clip about 5 to 200.
- **Never say or show "Vane".** Players rename the captain. Use "Captain" in dialogue and captions, or "First Mate" in the prologue, where Cassian is captain. The tool enforces this
  for captions and for quoted lines in `motion`; check voice scripts and on-screen text yourself.
- **Generate video at 720p.** The game draws movies into a 1280x720 texture, so 1080p costs more than twice as much and looks the same.
- **No git add, commit, push or pull** unless the user asks. Never credit an AI in a commit.
- **No voices yet.** Until there are voice actors, all speech is text in dialogue boxes. Don't generate voices or lip-sync.
- **You can't hear audio.** Report the measured loudness, then ask the user to watch and listen.
- Never delete a still, clip or sound file. They can't be regenerated. Rename rejected takes, such as `shot_02_reject1.mp4`.

## The shoot queue

Credits run out, so cutscenes are prepared in advance and wait until there are credits to make them.
`cutscenes/QUEUE.md` lists them in order. Everything for one video stays in its own `cutscenes/<id>/` folder.

- **When credits arrive:** run `python3 tools/ready.py` and `higgsfield workspace status`. Take the first Ready cutscene, open its
  `SHOOT.md`, and offer the user the next batch the balance covers. Each batch ends at a point where it's safe to stop.
- **Queue a video:** do steps 1 and 2 below, then fill in `check` and `fallback` on every shot, plus `batches` and `handoff`. Put the sound in
  `audio/` and settle the brief's open questions. `python3 tools/ready.py <id>` lists what is missing. When nothing is, it writes `SHOOT.md`.
  `build <id> --animatic` must also finish with no FAIL line, so the sound is already right.
- **States are worked out from the files:** Draft, Ready, Shooting, Made. Never edit `QUEUE.md` or `SHOOT.md` by hand; rerun the tool.
- **Run `ready.py <id>` again before spending.** It compares every line with the game's `script.md`, which may have changed while the video waited.
- Preparing is free. Never run a paid job to prepare a video.
- When the user approves a storyboard, put the date in `queue.approved`.

## Workflow

Run everything from this folder. `python3 tools/cutscene.py doctor` checks the setup.

1. **Brief.** `python3 tools/cutscene.py new <id> --title "..."`, then fill in `brief.md`. Take the story from
   `../Ransom_Skies_Unity_Project/script.md`. Search that file; it is very long. If the scene already has an
   in-engine version, read it in `Assets/Game/Resources/Cutscenes/`.
2. **Storyboard.** Load the `video` skill and read `bible/style.md`, then write the shots in `cutscene.json`, with a `board` note on each.
   Draw a first and last panel per shot as `board/shot_NN_start.png` and `_end.png`; `p_heist_intro/board/draw.py` is a free example.
   `python3 tools/storyboard.py <id>` writes `storyboard.html`, and `build <id> --animatic` cuts the panels together with sound.
   Show the user both, with the price and open questions, before going on.
3. **Stills.** `plan <id>` prints the exact command for each missing still and clip, and `--batch 1` only the first batch. After approval, run the still command,
   download the result to `stills/shot_NN.png`, and look at it. Check face, costume, hands, stray text and safe areas.
4. **Clips.** Run the video command and save the result as `shots/shot_NN.mp4`. Look at frames from the start, middle and
   end. Reject face drift, costume changes, melting hands or a lost ink outline.
5. **Sound.** Put music, effects and voice in `audio/`, then list them under `music` and `cues`.
6. **Build.** `build <id>` writes `out/<id>.mp4`, `out/sheet.png` and `out/joins.png`. Look at both pictures. Fix every FAIL line.
   `--animatic` works at any stage: it uses finished clips, then stills, then panels.
7. **Hand-off, only when the user asks.** `export <id>` is a dry run; `--write` copies the movie into Unity.
   - Read `../.agents/claims.md` first and claim every file you will touch.
   - Set `"movie": "<id>"` on the story phase in `campaign_content.json`. That file is often claimed, so wait if it is.
   - The movie and that line must land together. The game's `CutsceneTests` fail if either is missing.
   - Follow the game's `ship-cinematic` skill for testing. Never build or install the APK unless asked.

Log every paid job in the cutscene's `brief.md`.

## cutscene.json

| Field | Meaning |
|---|---|
| `style` | Optional. `{"still": "...", "motion": "..."}` replaces the style text from `pipeline.json` for this movie |
| `shots[].duration` | Seconds in the finished movie |
| `shots[].tier` | `budget` (Kling O3, cheapest, can end on an exact frame), `camera` (free push over the still), `standard` (Kling 4.0 Flash), `landing` (Kling 3.0, ends on an exact frame) or `hero` (Seedance 2.5) |
| `shots[].camera` | For the `camera` tier: `{"zoom": [1, 1.07], "turn": [1.4, 0.12]}`. `turn` is when, and how fast, it blends to `end_still` |
| `shots[].refs` | Portrait names, such as `Morrow`. Files in `bible/` win over the game's portraits |
| `shots[].end_refs` | The one picture `end_still` is made from, in place of `refs` and the first still |
| `shots[].check` | What to look for in a take. Start each line with `First frame:`, `Last frame:` or `Clip:` |
| `shots[].fallback` | What to do if takes keep failing or credits run out, free if possible |
| `queue` | `{"order": 1, "approved": "2026-12-22"}`. Place in the queue, and when the user approved the storyboard |
| `batches[]` | `{"name", "goal", "stop", "jobs": ["1 still", "4 end still", "1 video"]}`. Paid jobs in groups, with what to decide after each |
| `handoff[]` | Notes for putting this movie in the game |
| `shots[].still` | What the first frame shows. Used for the still only |
| `shots[].end_still` | What the last frame shows. Not for `standard`. Costs one more still |
| `shots[].motion` | What moves. Don't describe the still again |
| `shots[].transition` | How this shot begins: `{"type": "dissolve", "seconds": 0.5}`. Types: `cut` (default), `dissolve`, `flash`, `black` |
| `shots[].board`, `board_end` | Storyboard notes. Copy the keys from `_template` |
| `shots[].trim_start` | Seconds to cut from the front of the clip |
| `shots[].use_audio`, `audio_gain_db` | Keep the clip's own sound, and how loud |
| `music` | `{"file": "audio/music.wav", "gain_db": -12}` or `null` |
| `cues[]` | `{"file": "audio/hit.wav", "at": 3.2, "gain_db": -6}` for effects, voice lines and music that starts or stops. Optional: `start`, `seconds`, `fade_in`, `fade_out`, and `"temp": true` for placeholders, which a final build refuses |
| `captions[]` | `{"start": 1, "end": 3, "speaker": "Morrow", "portrait": "Morrow", "text": "..."}`. Add `"new_line": true` if the line isn't in the game's script. `"pause": {"after": "was...", "seconds": 1.5}` stops typing there, then finishes the line. Drawn as a dialogue box like the game's. Leave out `speaker` and `portrait` for narration. `portrait` can also be a picture in a cutscene, such as `"<id>/board/art/RiaBox.png"` |

The game's movie player has no subtitles, so `build` adds the dialogue boxes. The clips stay clean, so changing a line costs nothing.
The look is under `dialogue` in `pipeline.json`. The tool refuses lines that are too fast to read. Never ask a video model for text or speech.

## Stills that work

- Give the image model one picture and ask for one or two changes. Several references at once gave doubled people and wrong faces.
- The picture can be a frame from an earlier shot or a storyboard panel ("This is a rough collage. Redraw it as one finished picture").
- Name files from a cutscene in `refs` as `"<id>/stills/shot_07_end.png"`. The still doesn't have to exist yet; `plan` says to make it first.

## Clean joins

- Plan every join before making stills: what the last frame shows, what the next first frame shows, and what the sound does across it.
- Use a straight cut by default. Use a dissolve or flash only where smoke, fire, light or a jump in time gives a reason.
- Keep all cameras on one side of the line between two characters, so each keeps their side of the screen and faces the other.
- To hide a join, use `end_still` to end a shot on smoke, fire or a matching shape, in the same part of the frame as the next shot's.
- The first frame of a shot must still show the face or ship, because the video model sees nothing else.
- A transition never changes the movie's length. The earlier clip runs on under it, and `plan` asks for the extra seconds.
- Start impact sounds 2 or 3 frames before the cut, and run one background sound under a whole location.

## Models and prices

Prices are from 21 December 2026. `plan` always asks for the current ones.

| Use | Model | Price | Limits |
|---|---|---|---|
| Stills | `nano_banana_flash` at 1k | 1.5 | Takes several reference images |
| Cheapest clips | `kling_o3_flf`, sound off | 1 a second | 3 to 15 s, can aim for a last frame. Holds faces well; watch for extra hands |
| Most shots | `kling_4_0_flash` | 1.5 a second | 3 to 20 s, can't aim for a last frame |
| Exact last frame | `kling3_0`, sound off | 1.5 a second | 3 to 15 s |
| Big moments | `seedance_2_5` at 720p | 7 a second | 4 to 30 s |
| Effects, ambience | `seed_audio` | about 0.5 | |
| Music | `elevenlabs_music_v2_5` | about 4.4 for 30 s | |

- A 60-second movie of about 12 shots is roughly 115 credits in Kling or 445 in Seedance, before retakes.
- Seedance's `--draft true` costs 15 for 5 s against 35 at 720p. Use it to test a difficult hero shot.
- Change defaults in `pipeline.json`. Run `higgsfield model get <model>` before using a new option. The live list is
  newer than the installed skill's notes.

## Delivery format

H.264 High 4.0, 1280x720, 24 fps, AAC 48 kHz stereo, -14 LUFS, under 20 MB a minute. These match
`Assets/Game/Scripts/MoviePlayer.cs` and the movie already in the game. `check <file.mp4>` tests any file against them.

Movies ship inside the app and the APK is already about 200 MB. Google Play limits the base download, so tell the user
the total size of all movies before exporting more than a few.

## Two ways to make a cutscene

- **Here:** AI-generated video. Costs credits. Best for faces, emotion and spectacle.
- **`../Cinematics_Project/`:** Blender renders. Free, exact and repeatable. It bans paid APIs, so never run
  Higgsfield from there.

Both write to the same Unity movies folder, so ids must not clash. `export` refuses to replace a different movie without
`--replace`. Ask the user before using it.

## Skills

- `video`: directing, shot lists and motion prompts. Use it for step 2 and for fixing a bad take. Where it differs from
  this file, this file wins:
  - One shot per clip. Don't use its multi-shot prompts; the tool cuts the shots together.
  - Write only the shot in `still` and `motion`. The tool adds the style text, length and size.
  - It covers Kling up to 3.0. Its image-to-video advice is a starting point for Kling 4.0 Flash, not a spec.
  - Take models from `pipeline.json`, not from its model picker.
  - Its keyframe guide avoids faces. Ours should show them.
- `higgsfield-generate`: model options, media inputs and errors. Its advice to skip price checks does not apply here.
- `higgsfield-faceless-video`: only for a narrated montage, such as a lore recap.
- `fiction-story-writer`: dialogue and scene structure.
- The other installed Higgsfield skills cover ads, shops, websites and thumbnails. Ignore them for cutscenes.

## Layout

```
pipeline.json        models, style text, delivery format, paths to the game
bible/               style guide, character and location references; models/ has full-body outfits from the game's 3D models
cutscenes/QUEUE.md   what to make next (written by tools/ready.py)
cutscenes/<id>/      brief.md, cutscene.json, SHOOT.md, storyboard.html, board/, stills/, shots/, audio/, out/ (out/ is rebuilt and git-ignored)
tools/cutscene.py    doctor, new, plan, build, check, export
tools/ready.py       the shoot queue: checks a cutscene is ready, writes SHOOT.md and QUEUE.md
tools/storyboard.py  storyboard page and moving panels
tools/model_refs.py  free full-body outfit pictures, rendered from the game's 3D models
tools/tests/         python3 -m unittest discover tools/tests
```
