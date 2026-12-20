# Fastest Run-Length Encoder

Adaptive Python run-length encoder: interleaving when no letter repeats,
a pair-table byte loop for short runs, and groupby for very long inputs.
Reads the single file in /input and writes the encoding to /output.

## Run it

```sh
python3 -P -s main.py
```
