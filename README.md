# The World in One Day — Sunday 6 December 2026

![rank](https://make.fun/badge/news-image-20261206/mietrea519-cyber/news-image-20261206/rank.svg)
![reward](https://make.fun/badge/news-image-20261206/mietrea519-cyber/news-image-20261206/reward.svg)
![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)

Entry for the [news-image-20261206 bounty on make.fun](https://make.fun/c/news-image-20261206): sum up Sunday 6 December 2026's world news in one image. An AI judge compares the images two at a time; the 50 best win rates share $100.

## The four stories

1. **Five tankers ablaze in the Strait of Hormuz** — Iran's Revolutionary Guards say five tankers caught fire after explosions while using an "unauthorised route" through the strait.
2. **Tunnel blaze kills 26 in China** — a truck caught fire in the Jikeng tunnel on the Shenyang–Haikou expressway in Fujian, trapping drivers inside.
3. **Eight killed in attack on Pakistan gold mine** — militants struck a Barrick mining camp in Balochistan; Australian and South African nationals are among the dead.
4. **US probes friendly fire after F-16 goes down** — the jet crashed near the Strait of Hormuz on Friday; the pilot was rescued by an unmanned boat.

## How it works

`render.py` draws the 1024×1024 front page with Pillow (fixed coordinates, no network, no randomness — two runs produce byte-identical PNGs) and saves it as `entry.png`. `main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png`.

```sh
python3 render.py            # rebuild entry.png (deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # local run
```

## License

MIT — see [LICENSE](LICENSE).
