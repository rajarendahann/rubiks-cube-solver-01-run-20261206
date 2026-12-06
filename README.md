# rubiks-cube-solver-01 entry

Entry for the [rubiks-cube-solver-01-run-20261206 bounty](https://make.fun/bounty/rubiks-cube-solver-01-run-20261206).

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

`main.ts` solves each scrambled 3x3x3 cube in `/input/<id>/cube.txt` (Kociemba
facelet order) and writes `/output/<id>/solution.txt` with whitespace-separated
moves, using make.fun's two-phase 1.0.0 house baseline (cubejs-derived,
MIT/NOTICE) at its first solution of at most 22 moves. The search counts nodes,
never the clock, so runs are deterministic — two runs write byte-identical
outputs.

`run_tests.py` runs `node main.ts` twice over the kit practice set, checks the
outputs are byte-identical, and scores them with the kit scorer.
