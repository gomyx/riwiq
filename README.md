# riwiq

I wrote riwiq after the third time gray check in color values broke a release; it is one Python file.

riwiq - gray check for color values, in Python

## More docs

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)
- [Releases](https://github.com/gomyx/riwiq/releases)
- [Wiki](https://github.com/gomyx/riwiq/wiki)

## Running it

```sh
python -m riwiq sample.color
```

From code:

```python
from main import run

code = run(["--write", "sample.color"])
raise SystemExit(code)
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Motivation

Background. SRGB values are gamma-encoded, so averaging them darkens the result. On top of that, WCAG contrast uses relative luminance, not perceived lightness.

## Getting it

```sh
pip install git+https://github.com/gomyx/riwiq
```

Single file, standard library only. Works on Python 3.10 or newer.

## What it catches

- HSL lightness is not perceptually uniform; OKLCH is closer.
- Alpha may be written as 0-1 or as a percentage.
- Named CSS colors differ slightly from X11 names with the same spelling.
- Hex colors come in 3, 4, 6 and 8 digit forms.

## Flags

| Option | Effect |
|---|---|
| `--format ndjson` | one JSON object per finding |
| `--fail-fast` | stop at the first finding |
| `-` | read from stdin |
| `--silent` | suppress output; rely on the exit code |

## Known gaps

Speed is secondary to correct, repeatable results.

## Questions

**Will it modify my color values?**
No. `--write` creates a separate file and leaves the original alone.

**Is the ordering deterministic?**
Findings are ordered by position, then by rule name.

**Why one file?**
So it can be vendored into a repo and reviewed in a few minutes.

**How big can inputs be?**
Inputs are processed color by color, so size is bounded by disk, not memory.


## Helping out

Bug reports with a tiny reproducing color get fixed first.

## Notes on color values

SRGB values are gamma-encoded, so averaging them darkens the result. WCAG contrast uses relative luminance, not perceived lightness. HSL lightness is not perceptually uniform; OKLCH is closer. Alpha may be written as 0-1 or as a percentage. Named CSS colors differ slightly from X11 names with the same spelling. Hex colors come in 3, 4, 6 and 8 digit forms.

## Sample output

```
riwiq [repair] color #1: sRGB values are gamma-encoded, so averaging them darkens the
riwiq [pass] color #2: WCAG contrast uses relative luminance, not perceived lightne
riwiq [repair] color #3: HSL lightness is not perceptually uniform; OKLCH is closer
riwiq [pass] color #4: alpha may be written as 0-1 or as a percentage
riwiq [pass] color #5: named CSS colors differ slightly from X11 names with the sam
riwiq [repair] color #6: hex colors come in 3, 4, 6 and 8 digit forms
riwiq [repair] color #7: sRGB values are gamma-encoded, so averaging them darkens the
riwiq [repair] color #8: WCAG contrast uses relative luminance, not perceived lightne
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Output is ordered and reproducible. Ambiguity is reported, never guessed. Findings go to stdout, diagnostics to stderr.

## History

- v0.1.0: initial tagged release.
