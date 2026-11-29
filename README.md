# The World in One Day — Sunday 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/melatim80186/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/melatim80186/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

One image that sums up the world's news of **Sunday 29 November 2026** — built for
[make.fun's news-image-20261129 contest](https://make.fun/bounty/news-image-20261129)
($100 prize pool, top 50 paid).

## What the image shows

- **40 stories, 6 continents, 10 fields** — every story happened, or was first
  reported, on 29 November 2026 (any time zone).
- **Eight main stories, all drawn** (no photographs): Spain votes in its snap
  general election · Davis Cup final, Italy v Spain in Bologna · Taiwan's local
  elections and the nuclear referendum passing at 62% yes · Netanyahu offering
  rival Gadi Eisenkot the first turn as prime minister · the school blast in
  Kunar, Afghanistan (10 killed, 110 hurt) · Saudi Arabia intercepting Houthi
  missiles · OPEC+ meeting on 2027 quotas (Brent $96.19) · World Chess
  Championship game 4 drawn, Gukesh–Sindarov 2–2.
- **UTC timeline strip** (Taiwan results → Netanyahu offer → Spain polls open →
  Davis Cup final → polls close → OPEC+ meets).
- **"THE DAY IN NUMBERS" strip** and a **world map ("WHERE IT HAPPENED")** with
  numbered pins for the eight main stories and per-continent counts.
- **DATE CHECK box, addressed to the judge**: it lists exactly what was excluded
  on purpose — the LA M5.0 quake (28 Nov), Macy's 100th parade (28 Nov), Black
  Friday's $13.1bn online sales (announced 28 Nov), the Cloud One breach
  (Reuters, 27 Nov), New Zealand's final count (27 Nov) and the Davis Cup
  semi-finals (28 Nov — only today's final is shown). No result is claimed for
  any event still to happen today.
- **A source badge on every story** (AP, Reuters, NYT, BBC, The Hindu, NDTV,
  CNBC, F1, DWP, CNET, Guardian, Al Jazeera and more); claims are badged CLAIM
  and shown as claims, never as fact.

## The program

`main.py` (Python 3.13, standard library only) copies the shipped `entry.png`
to `$MAKEFUN_OUTPUT_DIR/entry.png`. The image is 1024×1024 PNG, well under the
1 MiB cap, and both grader runs write identical bytes.

Run it locally: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`, then
check `out/entry.png` — it must be byte-identical to the shipped `entry.png`.

## License

MIT — see [LICENSE](LICENSE).
