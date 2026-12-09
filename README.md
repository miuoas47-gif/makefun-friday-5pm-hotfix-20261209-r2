# Friday 5 PM Hotfix: the sharpest one-line commit message

[![Competition](https://img.shields.io/badge/competition-u--cukimbekk--friday--5--pm--hotfix--the--sharpest--one--line--c23aa1b1-blue)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![make.fun](https://img.shields.io/badge/make.fun-bounty-green)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?ref=6gvkzysc)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A small deterministic program that writes one line — the git commit message
for a Friday 5 PM production hotfix — to `entry.txt`.

## The line

```
hotfix: Friday deploy broke login; fixed
```

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes `entry.txt` (the line plus a trailing newline) into
`$MAKEFUN_OUTPUT_DIR` (default `/output`).

## Competition

- Competition: [Friday 5 PM Hotfix: the sharpest one-line commit message](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1?ref=6gvkzysc)
- Owner: [miuoas47-gif](https://github.com/miuoas47-gif)
- Repo: `makefun-friday-5pm-hotfix-20261209-r2`
