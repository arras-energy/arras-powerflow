"""The class validation (`_validate/`): the classes extracted from
gridlabd's C++ source in `_validate/data/` match the registered classes,
with only the differences recorded in `_validate/README.md`, and the
extractor reads the publish calls it relies on"""
# pylint: disable=missing-function-docstring,line-too-long

import os
import copy
import json
import importlib.util

import pytest

VALIDATE = os.path.join(os.path.dirname(__file__), "..", "_validate")
"""The validation folder (not a package, not installed)"""

def _load(name:str):
    spec = importlib.util.spec_from_file_location(name, os.path.join(VALIDATE, f"{name}.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

validate = _load("validate_classes")
extract = _load("extract_classes")

EXPECTED = [
    "node.frequency_measure_type: description gridlabd 'PLL frequency measurement', arras 'Frequency measurement dynamics-capable implementation'",
    "node.GFA_trip_method: description gridlabd 'GFA trip for over-voltage', arras 'Reason for GFA trip - what caused the GFA to activate'",
    "load.power_pf_A: default gridlabd '1 pu', arras '0.0'",
    "load.current_pf_A: default gridlabd '1 pu', arras '0.0'",
    "load.impedance_pf_A: default gridlabd '1 pu', arras '0.0'",
    "load.power_pf_B: default gridlabd '1 pu', arras '0.0'",
    "load.current_pf_B: default gridlabd '1 pu', arras '0.0'",
    "load.impedance_pf_B: default gridlabd '1 pu', arras '0.0'",
    "load.power_pf_C: default gridlabd '1 pu', arras '0.0'",
    "load.current_pf_C: default gridlabd '1 pu', arras '0.0'",
    "load.impedance_pf_C: default gridlabd '1 pu', arras '0.0'",
    "triplex_node.frequency_measure_type: keywords gridlabd {'PLL': 3, 'SIMPLE': 2, 'NONE': 1}, arras {'PLL': 2, 'SIMPLE': 1, 'NONE': 0}",
    "triplex_node.frequency_measure_type: description gridlabd 'PLL frequency measurement', arras 'Frequency measurement dynamics-capable implementation'",
    "triplex_line: properties gridlabd [], arras ['configuration', 'length']",
    "currdump: properties gridlabd ['group', 'runtime', 'filename', 'runcount', 'maxcount', 'interval', 'filemode', 'mode', 'version'], arras ['group', 'runtime', 'filename', 'runcount', 'maxcount', 'mode', 'filemode', 'version', 'interval']",
    "currdump.mode: description gridlabd None, arras 'dumps the currents in either polar or rectangular notation'",
]
"""Differences recorded in `_validate/README.md` (the class definitions that
differ from gridlabd's, arras-energy/arras-powerflow issue: see the README)"""

COMMIT = "076e78a6c16b2fbe472a31854f87bfee6deae5a9"
"""gridlabd commit of `_validate/data/gridlabd_classes.json` (the reference
version of `DESIGN.md`)"""

def test_classes_match_gridlabd(capsys):
    assert validate.main() == len(EXPECTED)
    lines = capsys.readouterr().out.splitlines()
    assert lines[:-1] == EXPECTED
    assert lines[-1] == f"{len(EXPECTED)} differences from gridlabd {COMMIT[:7]}"

@pytest.fixture(name="data")
def fixture_data():
    with open(validate.DATA, encoding="utf-8") as fh:
        return json.load(fh)

def test_source_recorded(data):
    import powerflow # pylint: disable=import-outside-toplevel
    assert data["source"]["commit"] == COMMIT
    assert list(data["classes"]) == [x.NAME for x in powerflow.CLASSES]
    assert len(data["classes"]) == 56
    assert sum(len(x["properties"]) for x in data["classes"].values()) == 1382
    assert data["classes"]["fuse"]["parent"] == "link"
    assert data["classes"]["motor"]["passconfig"] == ["PRETOPDOWN", "BOTTOMUP", "POSTTOPDOWN",
        "UNSAFE_OVERRIDE_OMIT", "AUTOLOCK"]
    assert data["classes"]["powerflow_library"]["passconfig"] == [] # PC_NOSYNC is 0

def test_differences_found(data):
    changed = copy.deepcopy(data)
    classes = changed["classes"]
    fuse = classes["fuse"]
    fuse["properties"][0]["type"] = "int32"
    fuse["properties"][5]["description"] = "x"
    fuse["trl"] = 1
    fuse["passconfig"] = ["BOTTOMUP"]
    fuse["parent"] = "line"
    status = next(p for p in fuse["properties"] if p["name"] == "repair_dist_type")
    status["keywords"] = dict(reversed(list(status["keywords"].items())))
    limit = next(p for p in fuse["properties"] if p["name"] == "current_limit")
    limit["default"] = "60 A"
    classes["other"] = copy.deepcopy(fuse)
    diffs = validate.compare(changed)
    names = list(data["classes"])
    assert diffs[0] == f"classes: gridlabd {names + ['other']}, arras {names}"
    assert "fuse.phase_A_status: type gridlabd 'int32', arras 'enumeration'" in diffs
    assert "fuse.mean_replacement_time: description gridlabd 'x', arras 'mean time for replacing fuse when blown'" in diffs
    assert "fuse: trl gridlabd 1, arras 8" in diffs
    assert "fuse: parent gridlabd 'line', arras 'link'" in diffs
    assert any(x.startswith("fuse: passconfig gridlabd ['BOTTOMUP'], arras ") for x in diffs)
    assert "fuse.current_limit: default gridlabd '60 A', arras '9999 A'" in diffs
    assert any(x.startswith("fuse.repair_dist_type: keyword order gridlabd ") for x in diffs)

def test_same():
    assert validate._same("-1 s", "-1") # pylint: disable=protected-access
    assert validate._same("0", "0.0") # pylint: disable=protected-access
    assert validate._same(None, "") # pylint: disable=protected-access
    assert not validate._same("INIT", "OK") # pylint: disable=protected-access

SOURCE = r"""
// module/MODULE/MODULE.cpp (synthetic)
#include "widget.h"
#define TOP 0x04
typedef enum {LOW, MID=2, HIGH} LEVEL;
static PASSCONFIG passconfig = PASSCONFIG(PC_PRETOPDOWN|PC_BOTTOMUP);
EXPORT CLASS *init(CALLBACKS *fntable, void *module, int argc, char *argv[])
{
    widget_class = gl_register_class((MODULE*)module,"widget",sizeof(struct widget),passconfig|PC_OBSERVER);
    widget_class->trl = TRL_PROVEN;
    if ( gl_publish_variable(widget_class,
        PT_INHERIT, "gadget",
        PT_char256,"property",((char*)&my.property-(char*)&my),
            PT_REQUIRED,
            PT_DESCRIPTION, "property to " "play, with \"quotes\"",
        PT_double,"interval[s]",PADDR(interval), PT_DEFAULT, "-1 s", PT_OUTPUT, PT_OUTPUT,
        PT_enumeration,"level",PADDR(level),
            PT_DESCRIPTION, "level of the widget",
            PT_KEYWORD,"LOW",(enumeration)LOW,
            PT_KEYWORD,"HIGH",(enumeration)HIGH,
            PT_DESCRIPTION, "the high level",
        PT_enumeration,"mode",PADDR(mode),
            PT_KEYWORD,"MANUAL",(enumeration)MANUAL,
#ifdef SUPPORT_OUTAGES
        PT_double,"outage",PADDR(outage),
#else
        PT_double,"no_outage",PADDR(outage),
#endif
#define PUBLISH(TYPE,NAME,UNIT,DESCRIPTION) PT_##TYPE, #NAME "[" UNIT "]", get_##NAME##_offset(), PT_DESCRIPTION, DESCRIPTION
        PUBLISH(double,dt,"s","timestep"), PT_DEFAULT, "1h",
        PT_set,"bits",PADDR(bits),
            PT_KEYWORD,"TOP",(set)TOP,
            PT_KEYWORD,"ONE",(set)1,
        NULL) < 1 ) GL_THROW("unable to publish");
    /* PUBLISH_STRUCT(widget,double,ignored); */
    PUBLISH_STRUCT(widget,int32,count);
#if 0
    PUBLISH_STRUCT(widget,int32,disabled);
#endif
    library_class = gl_register_class((MODULE*)module,"library",sizeof(struct library),PC_NOSYNC);
}
"""

HEADER = r"""
// module/MODULE/widget.h (synthetic): its MANUAL is the one widget.cpp sees
typedef enum {MANUAL=5} MODE;
"""

OTHER = r"""
// module/MODULE/other.h (synthetic): another file's MANUAL
typedef enum {AUTO=0, MANUAL=1} OTHERMODE;
"""

@pytest.fixture(name="source")
def fixture_source(tmp_path, monkeypatch):
    """A gridlabd checkout with one synthetic module file and two headers"""
    folder = tmp_path / "module" / extract.MODULE
    folder.mkdir(parents=True)
    (folder / "widget.h").write_text(HEADER, encoding="utf-8")
    (folder / "other.h").write_text(OTHER, encoding="utf-8")
    monkeypatch.setattr(extract, "ORDER", ("widget.cpp",))
    return folder / "widget.cpp"

def test_extract(tmp_path, source):
    source.write_text(SOURCE, encoding="utf-8")
    data = extract.extract(str(tmp_path), "abc")
    assert data["source"]["commit"] == "abc"
    assert list(data["classes"]) == ["widget", "library"]
    widget = data["classes"]["widget"]
    assert widget["parent"] == "gadget"
    assert widget["passconfig"] == ["PRETOPDOWN", "BOTTOMUP", "OBSERVER"]
    assert widget["trl"] == 9
    props = {p["name"]: p for p in widget["properties"]}
    assert list(props) == ["property", "interval", "level", "mode", "no_outage", "dt", "bits", "count"]
    assert props["property"]["flags"] == ["REQUIRED"]
    assert props["property"]["description"] == 'property to play, with "quotes"'
    assert (props["interval"]["unit"], props["interval"]["default"]) == ("s", "-1 s")
    assert props["interval"]["flags"] == ["OUTPUT"]
    assert props["level"]["keywords"] == {"LOW": 0, "HIGH": 3}
    assert props["level"]["description"] == "the high level" # the last one, as class_define_map()
    assert props["mode"]["keywords"] == {"MANUAL": 5}
    assert (props["dt"]["unit"], props["dt"]["default"], props["dt"]["description"]) == ("s", "1h", "timestep")
    assert props["bits"]["keywords"] == {"TOP": 4, "ONE": 1}
    assert props["count"]["type"] == "int32"
    assert data["classes"]["library"] == {"parent": None, "passconfig": [], "trl": 0, "properties": []}

def test_extract_unknown_option(tmp_path, source):
    source.write_text(SOURCE.replace("PT_REQUIRED", "PT_NOSUCH"), encoding="utf-8")
    with pytest.raises(ValueError, match="unknown publish option 'PT_NOSUCH' after property"):
        extract.extract(str(tmp_path))

def test_preprocess():
    text = "a\n#if X > 1\nb\n#elif defined(Y) && !Z\nc\n#else\nd\n#endif\n#ifndef X\ne\n#endif\n"
    def kept(macros):
        return extract.preprocess(text, macros).split()
    assert kept({}) == ["a", "d", "e"]
    assert kept({"X": 2}) == ["a", "b"]
    assert kept({"X": 1, "Y": None}) == ["a", "c"]
    assert kept({"X": 1, "Y": None, "Z": 1}) == ["a", "d"]
    assert extract.preprocess("#if (\nx\n#endif\n", {}).split() == [] # unreadable: false
    assert extract.macros_defined(["#define A 3\n#define B\n#define F(x) x\n#define W_H\n#define V 0x10\n"]) \
        == {"A": 3, "B": None, "V": 16}

def test_expand_macros():
    text = '#define P(T,N,D) PT_##T, #N, get_##N(), D\nf(P(double,x,"y"), P(int32,z,"w"));\n#undef P\n'
    assert extract.expand_macros(text).strip() == 'f(PT_double, "x", get_x(), "y", PT_int32, "z", get_z(), "w");'

def test_includes():
    texts = {"a.cpp": '#include "b.h"\n#include <math.h>\n', "b.h": '#include "c.h"\n#include "a.cpp"\n', "c.h": ""}
    assert extract.includes(texts, "a.cpp") == ["c.h", "b.h", "a.cpp"]
