# Characters

- Tosbi (main): calm, curious turtle with a surprise shell. pipeline/tosbi.py. Voice: Kokoro af_heart, EN speed 0.92,
  TR speed 0.9, pitch x1.16 (`asetrate=SR*1.16,aresample=44100,atempo=0.95`).
- Zıpzıp (recurring friend, introduced 2026-11-16, first episode: vehicles / ep05): quick, impatient little rabbit who
  always wants to go first, and learns to take turns, share and wait (themes: patience, sharing, taking turns).
  Drawing: pipeline/zipzip.py `zipzip(x, y, scale, expr=happy|talk|surprised, blink, ear, look, flip, squash)`, faces left
  toward Tosbi, stands on the front grass (layout key ZIP). Colors: fur #F6D7B8, paws #E8B98F, belly #FFF4E6,
  inner ears/cheeks #FF9AA2, teal scarf #2BB3A3 with yellow dots #FFE066, outline #3B2A20.
  Voice: Kokoro af_bella, EN speed 1.0, TR speed 0.98, pitch x1.30 (engine VOICES["zip"]). In episodes.py a line part
  spoken by him has a third element "zip"; a segment with friend=True brings him in (hop in, hello, "Let's take turns!").
  Themes per segment: episodes.py `friend_lines` (hello / lesson / bye) override the default taking-turns lines
  (engine uses episodes.friend_lines(seg)). Episodes: vehicles/ep05 (taking turns), food/ep08 (sharing, 2026-11-28),
  opposites/ep11 (patience / waiting, 2026-12-05), toys/ep14 (playing together, 2026-12-12), forest/ep17 (being quiet / patience, 2026-12-19,
  first Zıpzıp episode with an animal-sound topic, to separate friend vs topic effect).
  Next: at most one new recurring character per month (next earliest: December 2026). 2026-12-07: not added yet –
  Zıpzıp's Shorts show no clear effect (13, 3, 0 views), so the data does not yet call for a second friend; owner asked first.
  2026-12-14: still no new character in December – Zıpzıp Shorts are the weakest (17, 6, 5, 4 views) and a second friend
  would add a second variable; revisit in January once ep17 (Zıpzıp + animal sounds) shows whether the friend or the topics held him back.
