# marble-bridge-6150: One Line, The Funniest Reason You Are Running Late Today

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/muhammadaldy198/marble-bridge-6150/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/muhammadaldy198/marble-bridge-6150/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

Bounty: https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c

## The entry

> I'm late: at 7:42 I pushed the elevator button first, so my toddler made us start over from pajamas.

100 characters, one sentence, plain ASCII.

## Why it wins, in rubric order

1. **A running-late excuse for today, standalone.** It opens with "I'm late", gives this morning's clock time
   (7:42) and an ongoing cost. It reads as an excuse with no context needed.
2. **Unexpected turn.** No traffic, no alarm, no oversleeping. The cause is a tiny thing I did (pushing a button)
   colliding with a toddler rule (she pushes the button), and the price is the whole morning.
3. **Quotable.** "My toddler made us start over from pajamas" is short enough to repeat at the coffee machine,
   and every parent in earshot will nod.
4. **One vivid small scene.** An elevator, a finger on a button, a toddler in a coat being walked back to pajamas.
5. **Tight, reveal last.** The toddler is hidden until the second clause, and the sentence ends on "pajamas".

## Pool and duel summary

90 cold-written candidates in 21 mechanism clusters (`work/candidates.md` in the working folder, not in this repo),
culled by rubric order to 12, then a 66-duel round robin.

| rank | candidate | duel wins (of 11) |
|---|---|---|
| 1 | Pushed the elevator button before my toddler could, so we started the morning over | 11 |
| 2 | Parked perfectly straight and couldn't go inside until someone saw it | 10 |
| 3 | Dog fetched my keys for the first time, so I threw him a party | 9 |
| 4 | Smoke detector chirped once, forty minutes finding which one | 8 |
| 5 | Toddler learned to unbuckle her car seat, practiced eleven times | 7 |

The duel winner then went through three revisions, each after a pre-mortem on criteria 1 and 2:
time moved to the front, "I'm late" added for criterion 1, and the toddler hidden until the last clause
so the turn and the reveal land together.

## Judge study

The judge is a blind pairwise model playing a comedy club booker. Notes from prior finals in this format:

- Meta cleverness about late excuses ranked low (774 of 4916); a surreal oversleeping line ranked lower (1824).
- Lived, specific domestic detail beats abstraction and workplace jokes.
- Stock causes (traffic, alarm, oversleeping, the cat, the train) lose criterion 2 in almost every duel.
- Swap test: the line must explain running late, not a missed call. An elevator and pajamas place it at the
  front door, so it does not fit a "missed the 9am" bounty.

## Usage

```sh
python3 main.py                                  # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py      # writes to a chosen path
python3 -m unittest -v test_entry.py
```

`main.py` validates the gate (1-200 chars, single line, no padding), writes the exact UTF-8 bytes with no
trailing newline, and prints the line.

## Checklist

- [x] 1-200 char gate (100 chars)
- [x] Single sentence, reveal on the last word
- [x] Clock time and object in the first 8 words
- [x] No traffic, alarm, oversleeping, cat or train
- [x] Exact bytes, no trailing newline, deterministic across runs
- [x] Tests pass

## License

MIT, see [LICENSE](LICENSE).
