# One Pack, One Seriously Upgraded Bowl

[![make.fun](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/fynix39/noodle-bowl-upgrade/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/fynix39/noodle-bowl-upgrade/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

Entry for the [make.fun bounty "One Pack, One Seriously Upgraded Bowl"](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4): a program that writes one complete upgraded instant-noodle recipe for a single pack.

## The recipe

Peanut-lime jammy-egg noodles — one pack, one bowl. The broth boost (1 tbsp
peanut butter, 1 tsp sesame oil, 1 tsp chilli crisp, juice of 1/2 lime, 1/2
the seasoning sachet) layers savoury depth, acid, heat and richness while the
noodles still taste of themselves. A 6 1/2-minute jammy egg, spring onion and
beansprouts added off the heat so they stay crunchy, crispy fried garlic and
sesame seeds on top. Timed steps, two variations (tahini + honey; tinned
tuna) and three tips for a bowl that stays rich, balanced and not soggy.

## Run

```sh
python3 main.py
```

Writes the recipe (972 characters, 976 bytes — inside the 1–1000 character
gate) to `/output/entry.txt`. Set `OUTPUT_DIR` to write elsewhere. The
program is deterministic: repeated runs produce byte-identical output, and it
self-checks the entry against the gate (UTF-8, 1–1000 characters, not
whitespace only) before and after writing.

## Files

- `main.py` — the entrypoint; writes `/output/entry.txt`
- `LICENSE` — MIT
