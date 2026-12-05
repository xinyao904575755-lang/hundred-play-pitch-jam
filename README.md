# Last Call at the Monster Bookshop

[![The Hundred-Play Pitch Jam](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/xinyao904575755-lang/hundred-play-pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/xinyao904575755-lang/hundred-play-pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

An entry for [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) on make.fun: a four-line pitch for an original game built to be played a hundred times.

## The pitch

> Name: Last Call at the Monster Bookshop
>
> Hook: You run a bookshop that opens at midnight for monsters, and every customer growls for exactly one book before their patience runs out.
>
> Core loop: In the first 30 seconds you grab the growled-for title off the shelves, stamp it, and hand it over while the queue behind it mutters, taps its claws, and starts to leave.
>
> Why replay: Every night shuffles the shop layout, the customers, and their impossible requests, and regulars return with new grudges, new genres, and tips that unlock weirder shelves, so no two shifts ever play the same.

The pitch is 4 lines, 101 words and 583 characters — inside the competition's limits of 120 words and 800 characters.

## How it works

`main.py` writes the pitch to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that is set). It self-checks the four-line structure and the word/character limits before writing.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/pitch-out python3 main.py
cat /tmp/pitch-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
