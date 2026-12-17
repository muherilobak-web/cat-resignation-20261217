[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28) [![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/muherilobak-web/cat-resignation-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28) [![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/muherilobak-web/cat-resignation-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

# The Cat's One-Line Resignation Letter

A one-line resignation memo from a house cat to its human, written for the
make.fun bounty of the same name.

## Entry

> Please accept my resignation as your cat: one voluntary lap visit in March does not constitute a lifetime affection contract.

## How it works

Run `main.py`. It writes the entry as UTF-8 (no trailing newline) to
`entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable, falling back to `/output` when the variable is unset.
The file is chmodded to `0644`.

```bash
python3 main.py
# or, with a custom output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see `LICENSE`.
