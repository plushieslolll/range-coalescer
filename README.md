# range-coalescer

Merge overlapping or adjacent inclusive integer ranges. Enter two space-separated endpoints per line.

Requires Python 3.10+ and uses only the standard library. Reads one UTF-8 file or standard input into memory. No network requests or input file changes.

## Try it

```sh
python3 main.py example.txt
python3 main.py < example.txt
```

### Sample input

```text
5 8
1 3
3 4
11 12
```

### JSON output

```json
[
  [
    1,
    8
  ],
  [
    11,
    12
  ]
]
```

Run the tests from this directory with `python3 -m unittest`. Use `python3 main.py --help` for CLI options.
