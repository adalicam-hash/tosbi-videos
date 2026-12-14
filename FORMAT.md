# Tosbi & Friends — production format

Channel: Tosbi & Friends (@TosbiFriends). Ages 2–6. Made for Kids. Calm pacing.
Character: Tosbi, a calm, curious turtle; a surprise pops out of his shell every episode (see pipeline/tosbi.py, palette in sheet).

## Language model (decided 2026-11-11)
- ONE video per episode, primary audio ENGLISH, extra YouTube audio track TURKISH.
- On-screen text stays ENGLISH (key words: colors, numbers, "Bye-bye!") — it teaches English to Turkish kids too.
- EN voice: Kokoro `af_heart`, speed 0.9, pitched with ffmpeg `asetrate=SR*1.16,aresample=44100,atempo=0.95`.
- TR track: same voice. Turkish parts = espeak-ng "tr" phonemes (replace `ɫ`→`l`) fed to Kokoro with is_phonemes=True;
  English words inside TR lines are voiced natively in English (e.g. "Kırmızı bir top! Red!").
- TR track = full mix (voice + music + sfx), because a YouTube audio track replaces the whole audio.

## Timing rules
- Visual event first (ball pops etc.), then lines in BOTH languages start after it.
- On-screen English word appears when the English word is spoken (both tracks).
- Lip sync (2026-11-16, owner feedback "ağız hareketlerinde sıkıntı"): the mouth follows the LOUDNESS of each
  speaker's EN voice frame by frame (closed / small / open), not a fixed flap over the union of EN+TR windows
  (old method: ~40% of mouth movement happened while the EN track was silent).
- Because one video serves both tracks, every TR line must be about as long as its EN line (TR/EN 0.8–1.25).
  Write short TR lines, give EN lines a little more, run `python3 pipeline/engine.py --check` (0 lines flagged)
  before rendering. The engine also speeds TR lines up by at most 20% to close small gaps.
- Leave short gaps after each new English word so the TR track can repeat it.

## Publishing
- Push the final EN video to this repo (shorts/ or long/), schedule it in Metricool (brand 8030099) as a DRAFT
  via raw.githubusercontent.com URL: type short/video, madeForKids=true, category EDUCATION, EN title, EN+TR description.
- Send the TR track mp3 to the owner; they add it in YouTube Studio → Subtitles/Languages → Turkish → Audio.
- HASHTAGS (owner rule 2026-11-23): keep languages apart. The main (English) description gets ENGLISH hashtags only;
  Turkish hashtags go only in the Turkish title/description (YouTube Studio → Diller → Türkçe), which the weekly summary
  gives the owner for every video together with its TR track. 3–5 hashtags each, the first 3 show above the title.
  Pick the highest-interest tags (vidIQ keyword_research when credits allow; never other brands' names like "Ms Rachel").
  EN base (vidIQ 2026-11-23: "toddler learning video" 108K/mo, "educational videos for kids" 111K/mo +60%,
  "learning videos for toddlers" 79K/mo, "baby learning" 99K/mo): #Shorts (Shorts only) + 1 topic tag (#AnimalSounds,
  #SeaAnimals, #FirstWords, #LearnColors ...) + #ToddlerLearningVideo #EducationalVideosForKids (+ #BabyLearning).
  TR base: #ÇocuklarİçinİngilizceÖğren + 1 topic tag (#HayvanSesleri, #İngilizceRenkler ...) + #OkulÖncesi #ÇocukVideoları.
- Owner approves every draft in Metricool. Nothing auto-publishes without approval.

## Engine
- `python3 pipeline/engine.py OUT v|h seg1,seg2 [--long]` builds video + EN/TR mixes from pipeline/episodes.py.
- Pair items (e.g. opposites) set `say` (spoken key word), `quiz_word` / `quiz_say` (long-video quiz) in episodes.py.
  Plural or short names set `where` (EN quiz question, e.g. "Where are the blocks?") and `tr_where` (TR question, for length).
- v = vertical Short (one segment, no repetition). h = 16:9 long video (several segments, --long adds 'say it with me' + 'where is the ...?' quiz).
- Zıpzıp: segment with friend=True + line parts tagged "zip" (see CHARACTERS.md).
- New content = add a segment to episodes.py (3 items) and, if needed, a drawing to items.py (original designs only).
- TR tracks are stored in tr_tracks/ for the owner to upload in YouTube Studio.

## Models (all free, fetched from GitHub releases / PyPI)
- kokoro-onnx: github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{kokoro-v1.0.int8.onnx,voices-v1.0.bin}
- pip: kokoro-onnx soundfile cairosvg phonemizer espeakng-loader librosa

## Growth & evolution (owner request 2026-11-11)
The owner wants the channel to grow with new characters and new kinds of stories, steered by what viewers watch.
- Every weekly run starts with a performance review: Metricool YouTube analytics (getAnalyticsAvailableMetrics /
  getAnalyticsDataByMetrics, brand 8030099) for the last 28 days — views, watch time / average view duration,
  subscribers per video. Compare Shorts vs long, topic vs topic, EN vs TR interest (comments are off for Made for Kids).
- Record findings in PERFORMANCE.md (date, what was measured, what it suggests, what you changed). Keep it short.
- Decide the week's plan from the data: double down on topics/formats that keep viewers, drop what doesn't.
  With little data (first weeks), keep the proven format and change one thing at a time so effects are measurable.
- New characters: original designs only (never resemble existing franchise characters). Introduce at most one new
  recurring character per month, give it a clear, simple personality, add it to CHARACTERS.md with its drawing function,
  colors and voice settings, and keep Tosbi as the main character so the brand stays recognizable.
  First planned friend: Zıpzıp, a quick, impatient little rabbit (themes: patience, sharing, taking turns).
- New story formats are welcome (mini adventures, songs with original lyrics, "Tosbi & friend" dialogues, bedtime calm
  episodes), extending pipeline/engine.py as needed. Keep: ages 2–6, calm pacing, no scary or unsafe behavior,
  English key words on screen, both EN and TR tracks, event-first timing.
- Any big change (new character, new format) is announced in the weekly summary, and still goes out as a draft only.

## Planned experiment: "soft 3D" look (owner approved 2026-11-23, run in week of 2026-11-30)
- Owner asked whether 3D-style visuals get more attention. Decision: no full 3D switch yet (too little data); instead test
  a "soft 3D" style in the existing SVG engine: radial-gradient shading on bodies/shell/items, soft highlight (rim light),
  blurred contact shadow on the ground, slightly deeper sky gradient. Same characters, same colors, same format.
- Apply it to ONE Short only (the Thursday slot, a Tosbi-only episode, not the Zıpzıp one) behind an engine flag
  (e.g. `--style soft3d`); the other two Shorts and the long video stay in the current flat style.
- Implemented 2026-11-30: `python3 pipeline/engine.py OUT v SEG --style soft3d` (engine.soft3d post-processes each frame's SVG:
  radial gradient per outlined shape, gradient contact shadow, deeper sky, shaded hills/clouds). First test: ep10 weather.
- Show the owner a before/after still in the weekly summary, flag it clearly, log it in PERFORMANCE.md, and compare its
  views over the following weeks against the flat Shorts. Switch everything only if it clearly wins.
- 2026-12-07: 2nd sample — ep13 winter (Thursday, Tosbi-only) also in soft 3D; all other videos flat.
- 2026-12-14: test ENDED. Both soft-3D Shorts (ep10 9 views, ep13 8) trailed the flat Tosbi-only Shorts of their weeks
  (29, 20) -> everything stays flat. The `--style soft3d` flag stays in the engine but is not used.

## "Guess the sound" format (2026-12-14, experiment)
- Item key `guess=dict(en=[..., ("en", "Who is it?")], tr=[..., ("en", "Who is it?")])` in episodes.py: before the pop, Tosbi
  gives the sound clue with the "?" thinking bubble and the words "Who is it?" on screen, waits ~1.4 s, then the shell pops
  and the reveal line names the animal (event-first still holds for the key word). First use: ep15 (cow, duck, pig).
- Compare against the normal-format animal-sound Short of the same week (ep16) before using it more widely.
