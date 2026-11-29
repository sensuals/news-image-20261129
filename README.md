# The World in One Day — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/sensuals/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/sensuals/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun competition
[news-image-20261129](https://make.fun/bounty/news-image-20261129):
**"Sum up 29 November's world news in one image."**

`draw.py` (Python 3 + Pillow) draws a one-page broadsheet, `entry.png`
(1024×1024), and `main.py` (standard library only) copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png`. The program is fully deterministic: two
runs write byte-identical PNG files, with no network access. All artwork is
drawn in code; no stock photos, no downloaded images.

## The image

- **Masthead:** "The World in One Day — Sunday 29 November 2026", 30 stories, 7 regions.
- **Hero stories:** Spain votes in a snap general election; Taiwan's nuclear
  referendum passes (7.43m yes, 4.56m no); Davis Cup final Italy v Spain in
  Bologna.
- **10 story cards** across the Middle East, Europe, Asia, South Asia, the
  Americas, tech, sport and science.
- **18 more stories** in the "Also on 29 November" list.
- **Numbers strip** (38.7m Spain voters, 7.43m Taiwan yes votes, 62% yes,
  350 seats, 15:00 Davis Cup final) and a **date-check box**: every story
  happened, or was first reported, on Sunday 29 November 2026.

## Stories and sources

Researched live on 29 November 2026 from BBC, Reuters, AP, The Hindu,
The New York Times, The Guardian, Al Jazeera, The Times and CNN.

| # | Story | Source |
|---|-------|--------|
| 1 | Spain votes in a snap general election (polls 09:00–20:00 CET, 38.7m voters, 350 seats) | Reuters |
| 2 | Taiwan nuclear referendum passes: 7,434,677 yes vs 4,557,768 no (62%); KMT takes 11 of 22 local posts; count confirmed 29 Nov | Taiwan CEC / CNA, Asia Daily |
| 3 | Davis Cup final: Italy v Spain, 15:00 CET, Bologna | ATP Tour, Reuters |
| 4 | Netanyahu offers rival Eisenkot the PM chair first in unity-government talks | BBC |
| 5 | Saudi Arabia intercepts Houthi missiles aimed at Riyadh airport and energy sites | The Hindu |
| 6 | UK net migration falls to lowest since 1997 | Daily Jagran / BBC |
| 7 | China tests new Taiwan landing tactics in coastal drills | Daily Jagran |
| 8 | Erdogan approves the Mecca Joint Defence Agreement (Pakistan–Saudi Arabia) | Daily Jagran |
| 9 | India moves on the delimitation bill (Lok Sabha seat shares frozen until 2051) | The Hindu / NDTV |
| 10 | Two American Airlines planes clip wings while taxiing at Reagan airport | BBC |
| 11 | AI models may have cracked maths behind secret codes, scientists warn | The Guardian |
| 12 | Rishabh Pant passes Stokes as top six-hitter in Test championship history | The Hindu |
| 13 | African cities (Lagos, Alexandria) are sinking faster than thought, satellites show | BBC |
| 14 | Far-right vigilantes inflamed France's street unrest, officials say | NYT |
| 15 | Brazilians lured by high pay were duped into fighting for Russia | NYT |
| 16 | Costa Rica bars UN rapporteur Francesca Albanese from entering for an award | BBC |
| 17 | Argentina fails to stop the Falkland Islands oil drilling project | BBC |
| 18 | 50+ Labour MPs call for a new assisted-dying law | BBC |
| 19 | Halk TV 'destroyed' by Turkish officials, its owner tells the BBC | BBC |
| 20 | Zelensky questions the 'strange' Trump–Putin friendship in a BBC interview | BBC |
| 21 | Gukesh v Sindarov, World Chess Championship game 4 drawn; scores level 2–2 | The Hindu |
| 22 | Arsenal v Man City headline Sunday's Premier League | BBC |
| 23 | Nathan Lyon dropped as Australia's top spinner after 13 years | Daily Jagran |
| 24 | Catherine joins a cancer support group in a new documentary | BBC |
| 25 | Actor and comedian PJ Gallagher dies aged 51 | BBC |
| 26 | Gamers use AI and leaked files to clone GTA 6 | BBC |
| 27 | Hera gives a first close look at DART's stadium-sized hole in an asteroid | NASA / Disclosure News |
| 28 | No lead in drinking water after the Iowa explosives blast, EPA finds | BBC |
| 29 | Supreme Court clears the way for Hockey India elections | Daily Jagran |
| 30 | Railways opens bookings for the Ayodhya–Janakpur train | Daily Jagran |

## Big stories deliberately left out (other days)

- **Los Angeles 5.0 earthquake** — Saturday 28 Nov, 09:30 PT (CNN, USGS).
- **Myanmar airstrikes on a wedding and a school** — Saturday 28 Nov (BBC, Reuters).
- **New Zealand election deadlock** — final count published Friday 27 Nov (AP, WSJ).
- **Taiwan voting itself** — polls were 28 Nov; only the confirmed count is a 29 Nov story, and it is labelled as such.
- **Macy's 100th Thanksgiving Day Parade** — stepped off Saturday 28 Nov.
- **UK DWP cyberattack confirmation, OpenAI v Apple countersuit, Peru
  helicopter crash, Hormuz tanker claims** — all reported 27–28 Nov.

## Run it

```sh
python3 draw.py            # writes entry.png (1024x1024, deterministic)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies entry.png to out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=a2tcya9q&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
