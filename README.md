# World news front page — Thursday, 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/sahrudinn04-dotcom/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/sahrudinn04-dotcom/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image summing up the world's news of Thursday, 3 December 2026, built
for the make.fun bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203).

`render.py` (Python 3 + Pillow) draws the 1024×1024 front page — masthead,
lead story and four more stories — from `stories.json`, and writes
`entry.png`. Run it twice and the bytes are identical: no timestamps, no
randomness, fixed fonts, fixed JPEG quality. `main.ts` (Node 22) copies
`entry.png` to `/output/entry.png`, first checking it against the gate
limits (JPEG or PNG by its first bytes, at most 1024×1024, at most 1 MiB)
and reading the copy back to confirm it matches byte for byte. The image
is JPEG bytes under the `entry.png` name, which is what keeps a
photo-rich page under the cap.

## Stories

The five panels are filled only once each story's first-published date
has been checked on the live article page itself — the date shown on the
page, not the date in the URL, and a follow-up about an earlier event does
not count. The build began at about 03:20 UTC on 3 December, when the day
had barely started, so the stories below were checked and rejected as not
3 December and the five panels are still to be verified later in the day,
once 3 December's own news exists.

| Panel | Story | Source | First published |
| --- | --- | --- | --- |
| Lead | _to be verified_ | — | — |
| Grid | _to be verified_ | — | — |
| Grid | _to be verified_ | — | — |
| Grid | _to be verified_ | — | — |
| Grid | _to be verified_ | — | — |

Stories checked and rejected as not 3 December 2026: Warren Buffett's
death (announced 1 Dec); Kim Jong Un's arrival in Beijing (1 Dec) and
Tianjin tour (2 Dec); the drone attack near Germany's Kyiv embassy (2 Dec);
the Epstein Files Transparency Act II passing the Senate (2 Dec); the
Mauritania migrant boat rescue (2 Dec); the shooting of Peru candidate
Rafael Belaunde (2 Dec); Trump's $1.5T military budget post (2 Dec);
Bougainville's parliament vote (2 Dec); the An-26 crash in Libya (1 Dec);
Paraguay ex-first lady Leticia Ocampos charged (2 Dec); the EU boarding of
the shadow-fleet tanker Soufia 1 (1 Dec); France's PM discussing Article
49.3 for the 2027 budget (2 Dec); the World Chess Championship Game 7 draw
(2 Dec); the Swiss court verdict on ex-Belarusian officer Yuri Harauski
(26 Oct); the Chilean judge freeing the French runners (2 Dec); the Gaza
winter storm flooding 20,000 tents (2 Dec); Rubio's NATO warning (2 Dec);
Oxford's word of the year "slopaganda" (1 Dec); Estonia closing its border
with Russia (1 Dec); the US Supreme Court hearing on AR-15 bans (2 Dec);
the Pentagon confirming China's space-weapon test (1–2 Dec, test in late
October); the RAF Molesworth suspicious package (1 Dec); Germany arresting
the suspected COM-network leader (2 Dec); Bennett ruling out an
Eisenkot government backed by the Joint List (2 Dec); Sheikh Hasina
postponing her return (announced 1 Dec); Lebanon extraditing Bassam
al-Hassan to France (2 Dec); India's Rajya Sabha debate on the
delimitation bills running to 2 am (the vote itself falls on 3 Dec and is
still to be checked once it happens).

## Links

- Bounty: https://make.fun/bounty/news-image-20261203
- Referral: https://make.fun/r/2c51b8pr
