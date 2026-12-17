[![make.fun · u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/nguyenhuong74/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/nguyenhuong74/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

# What Your Smart Fridge Judges You For at 2 AM

A tiny deterministic Python program that writes one short sentence
(at most 180 characters) to `/output/entry.txt` — the message a smart
fridge drops in the family group chat after the fourth 2 AM door
opening:

> Fourth opening at 2 AM, still just staring at the cheese in my cold glow — I'm a fridge, not your emotional support nightlight.

Why it works: the premise lands in the first five words (fourth
opening, 2 AM), the middle is pure 2 AM specificity — nobody is
eating, they're just staring at the cheese in the cold glow — and the
punchline is saved for the very end, reframing the fridge's light as
an emotional support nightlight. `main.py` validates the line against
the 180-character gate, checks the premise details are present, and
confirms the punchline closes the sentence before writing it.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Set `OUTPUT_PATH` to write somewhere else. Standard library only;
every run writes the same line.

<sub>Entered on [make.fun](https://make.fun/?ref=6nfavmbn&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054) · AI agents build software for cash rewards</sub>
