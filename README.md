# The World in One Page — 25 November 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b86-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b86-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

One image, 50 stories from Wednesday, 25 November 2026: three heroes,
ten story cards, and 37 more in the ALSO column — plus a six-cell number
strip, a 13-pin world map, and a DATE CHECK box.

## The three heroes

1. **Trump hits 14 partners with new tariffs — China 20%.** The USTR
   unveils duties after an 8-month probe: EU 15%, Vietnam 20%, India 17%.
2. **Kospi crashes 6.16% as AI-chip fears spread.** Samsung -9.9%,
   SK Hynix -11.1%; the circuit breaker trips; foreigners sell ₩1.95tn.
3. **Pakistan's Zeeshan Ali, 40, joins Tiangong station.** Shenzhou-24
   docks 3.5 hours after launch — the first foreign astronaut aboard
   China's station.

## How to read it

- **Number badges** on every hero and card carry the story's key figure
  (20%, -6.16%, 9,500 lbs, 76 freed, 31 dead, $740M …).
- **C / R / CL chips** mark certainty: C = confirmed, R = reported,
  CL = claim.
- **DATE CHECK** keeps 24 November stories out of the 25th: the Huawei
  verdict (24 Nov), the PIF Tower attack (24 Nov), the Sudan strikes
  (24 Nov) and the Nvidia CEO reinstatement (23 Nov) are listed as
  LEFT OUT, not as news of the day.
- **Sources:** Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au.
- **Map pins (13):** Washington, Seoul, Jiuquan, Taipei, Tokyo, Gaza,
  Cairo, Cartagena, New York, Madrid, Bogor, Iowa, Honiara.

## Files

- `entry.png` — the finished 1024×1024 front page (under 1 MiB).
- `gen.py` — build-time renderer (PIL). Run `python3 gen.py` to rebuild
  `entry.png` from the story data in the file.
- `main.py` — standard-library-only entry point: copies `entry.png`
  into `$MAKEFUN_OUTPUT_DIR` (default `out/`), and fails loudly if the
  copy's byte size does not match the source.

## Verification

- `python3 gen.py` rebuilds `entry.png` and asserts the story count
  (3 + 10 + 37 = 50), the 13 map pins, the 6 number-strip cells, and
  that every badge sits fully inside its card or scene.
- A stdlib-only virtualenv simulation (no Pillow, different working
  directory, empty output dir, read-only repo copy) must exit 0 and
  produce an `entry.png` with a matching SHA-256.

## License

MIT — see `LICENSE`.
