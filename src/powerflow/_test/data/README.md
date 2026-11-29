Test data
---------

`unbalanced_feeder.glm`: a 4.16 kV (2401.7771 V line-to-neutral) feeder of
two three-phase line sections, 2000 ft and 2500 ft, of IEEE 13-node feeder
line configuration 601, written for these tests (not a gridlabd autotest):

| node | loads |
| ---- | ----- |
| `n0` | swing node |
| `n1` | wye constant power: A 200+100j kVA, B 120+60j kVA, C 50+30j kVA |
| `n2` | delta constant power AB 100+40j kVA; wye constant current C 15+5j A; wye admittance B 0.002+0.0005j S |

The lines are `test_line` objects, the stand-in line class that
`conftest.py` registers (`StandInLine`), so the file runs only after
`register_test_line()`. `test_feeder_file` compares its node voltages with
the independent solution of `conftest.reference()`.

gridlabd's powerflow autotests (`module/powerflow/autotest/`) are not
ported yet. They were written for gridlabd's line, transformer, load, and
meter classes, which are now ported (decision 12.10); they are to be
ported here, with the changes made for `arras` listed in this README
(`TODO.md`).

`ieee37_open_delta.glm`: the IEEE 37-node test feeder (4.8 kV, three-wire
delta, underground) in gridlabd's GLM, with its substation regulator as an
`OPEN_DELTA_ABBC` bank (type A, `MANUAL`, `tap_pos_A 7`, `tap_pos_B 4`,
regulator `799781` from the swing node `799` to `781`). It was supplied by
the maintainer on 2026-11-29 for testing open-delta support; it is the same
model with `connect_type WYE_WYE` except for that line. `test_open_delta_ieee37`
checks the regulator output against the tap ratios and eight node voltages
against gridlabd's NR solution of the same file (gridlabd master 076e78a
with arras-energy/gridlabd#417, written with `-o out.json`; the values in
`IEEE37` in `test_powerflow_transformer.py`). The `arras` and gridlabd
voltages agree within 2.2e-6 (relative) at all 38 nodes.
