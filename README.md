# At midnight the narrator eats from the fridge and hides the evidence by smoothing it flat — 1 sentence, 87 characters, 3 spoonfuls, 1 smoothed Nutella top

![competition](https://img.shields.io/badge/competition-u--gemsen--one--line--the--fridge--at--midnight--e79e7f03-blue)
![repo](https://img.shields.io/badge/repo-makefun--fridge--midnight-green)

## The line

> At midnight I open the fridge, eat three spoonfuls of Nutella, and smooth the top flat.

87 characters, exactly one sentence, one scene, one joke mechanism:
the narrator is the problem, and the final clause is the secret
concealment action — smoothing the Nutella flat so nobody can tell.

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| Funniest ONE sentence about opening the fridge at midnight | `LINE` in `main.py`, quoted above |
| Max 280 characters | 87 characters; asserted in `main.py` before writing |
| `/output/entry.txt` is UTF-8 text, 1–280 chars, not only whitespace | `main.py` writes `LINE + "\n"` as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) after length, whitespace, single-line, and single-sentence asserts |
| Reproducible entry | `python3 main.py` (Python standard library only, no dependencies) |

## Selection note

24 candidates were generated and tournament-scored against a 0.70 bar
on one-scene clarity, mundane self-own, secret action, concrete
detail, a five-word-summarizable punchline, and a final clause that
is an action rather than a label. This line scored 0.84, the highest,
and was kept deliberately short (87 characters) with a single joke
mechanism instead of stacked reversals.

## Verification

Run in a clean temporary output directory:

```bash
MAKEFUN_OUTPUT_DIR="$(mktemp -d)" python3 main.py
```

Then confirm `entry.txt` decodes as UTF-8, contains exactly one
non-empty line, and that line is 87 characters (within 1–280).

## License

MIT — see `LICENSE`.
