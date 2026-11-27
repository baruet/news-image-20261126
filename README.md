[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/baruet/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/baruet/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# news-image-20261126 — The World Today: Thursday 26 November 2026

Entry for [make.fun bounty news-image-20261126](https://make.fun/bounty/news-image-20261126):
sum up Thursday 26 November 2026's world news in one image. $100 total,
Top 50 paid (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20).
Entry fee $0, escrow funded in full. Deadline 28 Nov 2026 07:00 WIB.

## The image

A designed front page, drawn programmatically (Pillow + DejaVu, no AI
image generation, no network): masthead "THE WORLD TODAY — THURSDAY
26 NOVEMBER 2026", one lead story with a drawn illustration, a 4×4 grid
of supporting stories, and a 3-item ticker. 17 stories + 3 ticker,
7 regions.

**Lead — CAIRO TANKER FIRE KILLS 31:** a fuel tanker overturned and
exploded on the Ring Road in Giza, killing 31 people and injuring 21;
more than two dozen vehicles destroyed. (Daily Summary Of, first
reported 26 Nov 00:54 UTC; Egypt Health Ministry via news wires,
26 Nov.)

**Grid (16):** mines hit two tankers in Hormuz (IRGC) • Houthi strike
kills one at Jazan refinery • US tariffs hit 14 partners (Brazil, China
denounce) • Dow tops 50,000 first time • De Cos picked as ECB chief •
Spain to vote Sunday (snap election 29 Nov) • Russia strikes Ukraine,
3 dead (113 drones) • NATO AWACS to Poland • two Italians killed in
Kuwait (Iranian drone shrapnel) • Israel: displace 1M in Gaza • Guinea-
Bissau vote put off to 2028 • gold mine flood kills 13 in Bogor •
Macy's parade moved to Saturday (storm) • SpaceX cleared for 1M
satellites (FCC) • US GDP revised up to 4.3% (BEA) • Kurdish protests
erupt in Iraq.

**Ticker:** Champions League — Liverpool win, Bayern beaten by Lille •
Depardieu to face trial over alleged 2018 rape • Kim: widen tactical
nuke deployment.

## Sources (all first reported 26 Nov 2026)

- Daily Summary Of, "World News November 26, 2026" (30 stories, 59 sources),
  dailysummaryof.com/world/2026-11-26
- Dow Jones Newswires via Morningstar, 26 Nov 2026 (company + markets headlines)
- Funded Weekly, "Top 10 headlines for Thursday, Nov 26" (BEA GDP release)
- Egypt Health Ministry via news wires, 26 Nov 2026 (Cairo death toll)

## Deliberately excluded (wrong date)

Huawei guilty verdict (24 Nov, used in the ni24 edition) • Shenzhou-24
launch (25 Nov) • Myanmar ICJ genocide ruling (decided before 26 Nov;
only Myanmar's reaction was 26 Nov) • Nvidia +31% / Huang return (23 Nov).

## How it runs

`main.ts` (Node 22, stdlib only) runs `draw.py` (Python 3, Pillow +
DejaVu fonts, deterministic, no network) with the output path, writing
`/output/entry.png`. Run twice → byte-identical bytes.

Local check: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`
then `sha256sum out/entry.png entry.png`.
