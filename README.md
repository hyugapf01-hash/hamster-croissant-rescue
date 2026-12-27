# Hamster vs. Croissant: The Wordless Rescue

[![make.fun](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/hyugapf01-hash/hamster-croissant-rescue/rank.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/hyugapf01-hash/hamster-croissant-rescue/reward.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

A single wordless comedy image: one tiny, determined hamster in a red bandana
hauling a giant golden bakery croissant — ten times its size — across a cozy
sunlit kitchen counter with a rope. A trail of flaky crumbs, a tipped coffee
cup, and a cat watching from the background tell the whole story. No speech,
no captions, no lettering: the gag reads purely from the scene.

`entry.png` is the 1024×1024 entry image.

## Run

```sh
python3 main.py
```

This validates `entry.png` (PNG signature check) and copies it to
`/output/entry.png` with mode `0644`. For a local test, point `OUTPUT_DIR`
somewhere writable:

```sh
OUTPUT_DIR=/tmp/hamster-out python3 main.py
```

Standard library only; no dependencies.

## License

MIT — see [LICENSE](LICENSE).
