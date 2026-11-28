Validation
----------

## Classes

Are the classes that the package registers the classes that gridlabd's
`module/powerflow` publishes? The behavior is validated by the tests,
against independent solutions and Kersting's examples (`../_test/`,
decision 12.10; gridlabd's autotests are not ported yet); this compares
the class definitions themselves.

Without a gridlabd build, the reference is gridlabd's C++ source rather
than `gridlabd --modhelp=json powerflow` (decision 1.6).
`extract_classes.py` reads the source and writes the classes it publishes
to `data/gridlabd_classes.json`; `validate_classes.py` compares that file
with the classes the package registers. `ORDER` in `extract_classes.py`
lists the source files in the order `init.cpp` registers their classes.
Run them from the repository root, with the package installed, on a
checkout of gridlabd (only `module/powerflow/` is read):

	python3 src/powerflow/_validate/extract_classes.py GRIDLABD_DIR COMMIT > src/powerflow/_validate/data/gridlabd_classes.json
	python3 src/powerflow/_validate/validate_classes.py [GRIDLABD_CLASSES_JSON]

`validate_classes.py` prints one line per difference and the number of
differences, which is also its exit code. `../_test/test_validate_classes.py`
runs it and checks that it finds only the differences recorded below.

### Inputs

| Input | File | Basis |
| ----- | ---- | ----- |
| gridlabd classes | `data/gridlabd_classes.json` | `extract_classes.py` on [arras-energy/gridlabd](https://github.com/arras-energy/gridlabd) `master` at 076e78a6c16b2fbe472a31854f87bfee6deae5a9 (2026-08-16, the reference version of `DESIGN.md`), extracted 2026-11-28 from the 56 files of `ORDER` (`module/powerflow/*.cpp`, with the module's headers for the constants): 56 classes, 1382 properties (the properties each class publishes itself, not those it inherits). |
| arras classes | the installed `powerflow` package | `load()` into an empty `arras.model.Model` |

### Procedure

1. Extract (once per gridlabd version): apply the conditional directives
   (`#if`, `#ifdef`, `#ifndef`, `#elif`, `#else`) for the macros the
   module's files define, so `#if 0` and `#ifdef SUPPORT_OUTAGES` blocks
   are skipped, and expand the function-like macros a file defines where
   it uses them (the `PUBLISH()` of the scheduled-load and building
   classes). For each class registered by the files of `ORDER`, in
   registration order, take the pass configuration of
   `gl_register_class()` (resolving a variable such as `motor.cpp`'s
   `passconfig`; `PC_NOSYNC` is 0, not a flag) and the `trl` set after it,
   then the properties of each `gl_publish_variable()` call and
   `PUBLISH_STRUCT()` macro in source order: `PT_INHERIT` (the parent
   class), name, unit, type, flags, keywords (values from the constants of
   the file and the headers it includes, then of the other files),
   `PT_DEFAULT`, and `PT_DESCRIPTION` (the last one after the property,
   as `class_define_map()` keeps it, including one written after a
   keyword). Comments are skipped. An unknown publish option stops the
   extraction.
2. Reset `arras.oclass.Class.registry` and load the module into an empty
   model (`Model.load_module("powerflow")`).
3. Compare the class order, and for each class its parent, pass
   configuration, `trl`, and properties in order: type, unit, flags (except `CHARSET`),
   keywords (names, values, and order), the default where the source
   publishes one (numbers compared as numbers), and the description.

### Results

2026-11-28, `powerflow` as moved from `arras` (decision 1.9) against
gridlabd 076e78a: the class order, every parent class, every pass
configuration and readiness level, and all but 13 of the 1382 properties
match in type, unit, flags, keywords, default, and description;
**16 differences**:

| Difference | Lines | Issue |
| ---------- | ----- | ----- |
| `load.power_pf_X`, `current_pf_X`, `impedance_pf_X` default to 0 (gridlabd: `1 pu`), so a ZIP load without them draws reactive power | 9 | arras-energy/arras-powerflow#4 |
| `node.frequency_measure_type`, `node.GFA_trip_method`, `triplex_node.frequency_measure_type` keep their own description; gridlabd publishes the description written after their last keyword | 3 | arras-energy/arras-powerflow#5 |
| `triplex_node.frequency_measure_type` keyword values 0, 1, 2 (gridlabd and `node`: 1, 2, 3) | 1 | arras-energy/arras-powerflow#5 |
| `triplex_line` publishes `configuration` and `length` again (gridlabd: inherited from `line` only) | 1 | arras-energy/arras-powerflow#5 |
| `currdump` publishes `mode`, `filemode`, `version`, `interval` after `maxcount` (gridlabd: `interval`, `filemode`, `mode`, `version`) and describes `mode` (gridlabd: no description) | 2 | arras-energy/arras-powerflow#5 |

The lines are `EXPECTED` in `../_test/test_validate_classes.py`; remove a
line there and here when its issue is fixed.

### Known gaps

- The extractor reads the publish calls, not a running gridlabd, so it
  cannot see properties published at run time or defaults that `create()`
  sets; `../_test/test_powerflow_module.py` checks those by hand.
- The globals are created with `gl_global_create()` and are not
  extracted; `../_test/test_powerflow_module.py` tests them.
- The keyword descriptions that gridlabd's source writes after
  `PT_KEYWORD` are not kept (gridlabd keeps none either: each replaces the
  property's description).
- The extractor handles the constructs this module's source uses; a new
  construct in a later gridlabd version may stop it (an unknown publish
  option) or need a change.
- Re-extract when the gridlabd reference version changes, and update this
  README and the expected differences in the test.

## References

1. `arras-energy/gridlabd`: `module/powerflow/` (`init.cpp` and the
   class files), `source/class.cpp` (`class_register()`,
   `class_define_map()`), `source/class.h` (`PC_*`, `TRL_*`),
   `source/gridlabd.h` (`PUBLISH_STRUCT()`).
