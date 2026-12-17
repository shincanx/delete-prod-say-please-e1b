# Delete Prod, Say Please

![make.fun bounty](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)
![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/shincanx/delete-prod-say-please-e1b/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/shincanx/delete-prod-say-please-e1b/reward.svg)

Entry for the [Delete Prod, Say Please](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9) bounty on make.fun: one short, polite, funny line left behind after accidentally deleting the production database, written as a courteous lost-and-found tag for the now-empty prod.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` uses only the Python standard library and writes the one-line note to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR`.
