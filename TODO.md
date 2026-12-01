# Package

- [x] Move the `powerflow` package from `arras` to its own distribution (see `DESIGN.md` group 1, decision 1.9, arras-energy/arras#103)
- [x] Class validation against gridlabd's source (see `src/powerflow/_validate/`, decision 1.6); its differences are #5 (#4 fixed)
- [x] Doctests of the README and the module docstrings
- [x] Create the `approved` and `priority: *` labels
- [x] Copy the open `arras` issues specific to the package (arras-energy/arras#65, #72, #74 are #1, #2, #3)
- [x] GitHub Pages deploys from the Documentation workflow (https://arras-energy.github.io/arras-powerflow; deployed from `main` since 2026-11-29)
- [x] Re-run Validation after the `arras` pull request for arras-energy/arras#103 is merged (arras-energy/arras#104, merged 2026-11-28; Validation passes on `main` against `arras` `main`)
- [x] Install `arras-powerflow` in the CI of `arras-generators`, `arras-commercial`, and `arras-residential`, whose tests load `module powerflow;` (decision 1.2; arras-energy/arras-generators#2, arras-energy/arras-commercial#10, arras-energy/arras-residential#5)
- [x] Data dictionary `DATAMODEL.json` and its Mermaid diagrams `DATAMODEL.md`, maintained by `.github/datamodel.py` (decision 1.10, #17)
- [ ] First release (`YEAR.MONTH.0`), after arras-energy/arras#103 is on `arras` `main`

# Module

- [x] Every class gridlabd's `module/powerflow` registers (decisions 12.1 to 12.35)
- [x] The `load` power factor defaults (#4)
- [ ] The other class definition differences (#5)
- [ ] Meters measure their own current injection (#1, #3)
- [ ] The IEEE 13 feeder of `test_fqm_constant_pq` converges with NR (#2)
- [ ] The `restoration` algorithm, and reliability (faults, reclosing, sectionalizing) with the `reliability` module (open question 12, arras-energy/arras#67)
- [ ] Every gridlabd autotest of `module/powerflow/autotest/` ported to `src/powerflow/_test/data/`, or listed as not ported with the reason (decision 12.10)
- [ ] Deltamode, frequency measurement, GFA, DER violation tests, violation recording, link ratings and limit checks (decision 12.9)
- [ ] Document the test file that `src/powerflow/_test/README.md` does not describe yet (`fault_check`; `building`, `ductbank`, `impedance_dump`, `line_sensor`, and `scheduled_load` are described), and add the modules missing from `MODULES` in `test_powerflow_module.py` to its doctest run
