# Friday 5 PM Hotfix — the sharpest one-line commit message

A small program that writes exactly one line: the git commit message for a
Friday 5 PM production hotfix.

## The line

```
fix: Friday 5pm deploy stops killing prod
```

It names what broke (the Friday 5pm deploy killing prod) and that it is
fixed, in the fewest hard words — and the wit comes from the hour itself.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (UTF-8, one line, 41 characters).

## License

MIT — see [LICENSE](LICENSE).
