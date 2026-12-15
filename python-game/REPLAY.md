# Offline trail replay

A teammate can check the Python follower targets before setting up the 3D game.
This exercise uses the standard library in Python 3.10 or newer. It needs no
game archive, web browser, Pyodide or network connection.

## Repeat the experiment

1. Open a terminal in the directory containing `replay.py` and `field.py`.
   Run `python replay.py --output result.json`. The console and the saved JSON
   should show 90 frames, six members, 540 target queries and 52 trail points.
2. Compare `linear_reads` (9,449) with `binary_reads` (3,838). The largest
   absolute coordinate difference, `max_position_error`, should be 0.0.
   The six entries in `last_targets` are the final target coordinates.
3. Run `python replay.py --members 1`. On the same route there are now 90
   queries, 2,475 linear reads and 795 binary reads, with zero coordinate error.
4. Run `python replay.py --route samples/invalid.json`. The second frame
   contains text in a numeric field. Expect an error identifying frame 2 and
   exit code 2. Run `python -m unittest -v test_replay` for all six checks.

The default input is relative to the script. Explicit input and output paths
are relative to the current working directory. Give `--output` a new filename
in an existing directory. A successful run replaces that output file.

## What is measured

The source game is *Chaoshan Little Planet* by Maker Jackie. Its trail lookup
already uses binary search. The new experiment compares the port with a
linear reference on identical data. It does not estimate frame rate or
claim that the original game used a linear scan.

`samples/route.json` contains only the player's 90 XYZ positions from a
controlled run of the Python edition with six followers. The capture used a
fixed 1/30-second step, with movement, a turn, a sprint and a stop. The sample
contains no account identifiers or saved progress. A custom route must be
a nonempty JSON array of XYZ triples with numeric coordinates in the range
−1,000,000 to 1,000,000. For example, try `[[0,0,1],[2,0,1],[2,2,1]]` with
`--members 1`. The final target should be `[2,1,1]`.

`compare()` starts with an empty trail. It feeds positions to `field.record()`,
which keeps the first point and records subsequent points at least 0.1 units
from the last one. For each frame, the first target is one unit back along the
trail. Each subsequent target is another 0.82 units back. Targets before the
start stay at the first point. The replay omits the game's initial prefilled
trail, terrain adjustment, catch-up motion and rendering.

`linear_sample()` searches from the oldest point. The actual `field.sample()`
uses binary search. Both use the same endpoint and interpolation rules.
`Point.d` counts reads of cumulative distance during each lookup, including
interpolation. Reads while recording the route are excluded. The sample
saves 5,611 reads (59.38%). The benefit depends on path length and where
targets fall. With a stationary player, both approaches read one distance
per query and tie.
