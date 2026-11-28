# pylint: disable=line-too-long
"""Extract the classes that gridlabd's `module/powerflow` publishes from its C++
source

Usage: python3 src/powerflow/_validate/extract_classes.py GRIDLABD_DIR [COMMIT] > src/powerflow/_validate/data/gridlabd_classes.json

Reads `GRIDLABD_DIR/module/powerflow/*.cpp` and `*.h` (a checkout of
[arras-energy/gridlabd](https://github.com/arras-energy/gridlabd)) and
writes JSON with, for each class that `init.cpp`'s `init()` registers, in
registration order: the class it inherits from (`PT_INHERIT`), the pass
configuration, the technology readiness level, and the properties in
publication order (from `gl_publish_variable()` and `PUBLISH_STRUCT()`),
each with its type, unit, flags, keywords (names and values, the values
resolved from the `enum` and `#define` constants of the file and the
module headers it includes, then of the other module files), default, and
description (the last `PT_DESCRIPTION` after the property, since
`class_define_map()` gives one that follows a keyword to the property).
`COMMIT` (optional) is recorded as the source version.

Before reading the calls, the conditional directives are applied for the
macros the module files define (so `#if 0` and `#ifdef SUPPORT_OUTAGES`
blocks are left out) and the function-like macros a file defines are
expanded where it uses them (the `PUBLISH()` of `building.cpp`,
`industrial.cpp`, `agricultural.cpp`, and `public_service.cpp`). These
steps are added to the template's extractor
(`arras-energy/arras-module-template`) for this module's source.

The JSON stands in for `gridlabd --modhelp=json powerflow`, which
needs a gridlabd build (decision 1.6). `validate_classes.py` compares it with the
classes the package registers.
"""

import os
import re
import sys
import json
import glob

PROPERTY_TYPES = ("double", "complex", "enumeration", "set", "int16", "int32", "int64",
    "char8", "char32", "char256", "char1024", "object", "delegated", "bool", "timestamp",
    "double_array", "complex_array", "real", "float", "loadshape", "enduse", "randomvar",
    "method", "string", "python")
"""gridlabd property types (`PT_<type>`)"""

FLAG_OPTIONS = {"PT_REQUIRED": "REQUIRED", "PT_DEPRECATED": "DEPRECATED", "PT_OUTPUT": "OUTPUT",
    "PT_HIDDEN": "HIDDEN", "PT_CHARSET": "CHARSET", "PT_DYNAMIC": "DYNAMIC"}
"""Property options that set a flag"""

TRL = {"TRL_UNKNOWN": 0, "TRL_PRINCIPLE": 1, "TRL_CONCEPT": 2, "TRL_PROOF": 3,
    "TRL_STANDALONE": 4, "TRL_INTEGRATED": 5, "TRL_DEMONSTRATED": 6, "TRL_PROTOTYPE": 7,
    "TRL_QUALIFIED": 8, "TRL_PROVEN": 9}
"""Technology readiness levels (gridlabd `source/class.h`)"""

MODULE = "powerflow"
"""gridlabd module folder (`module/MODULE/`)"""

ORDER = ("powerflow_object.cpp", "powerflow_library.cpp", "node.cpp",
    "link.cpp", "capacitor.cpp", "fuse.cpp", "meter.cpp", "line.cpp",
    "line_sensor.cpp", "line_spacing.cpp", "overhead_line.cpp",
    "underground_line.cpp", "overhead_line_conductor.cpp",
    "underground_line_conductor.cpp", "line_configuration.cpp",
    "transformer_configuration.cpp", "transformer.cpp", "load.cpp",
    "regulator_configuration.cpp", "regulator.cpp", "triplex_node.cpp",
    "triplex_meter.cpp", "triplex_line.cpp",
    "triplex_line_configuration.cpp", "triplex_line_conductor.cpp",
    "switch_coordinator.cpp", "switch_object.cpp", "substation.cpp",
    "pqload.cpp", "voltdump.cpp", "series_reactor.cpp", "restoration.cpp",
    "frequency_gen.cpp", "volt_var_control.cpp", "fault_check.cpp",
    "motor.cpp", "billdump.cpp", "power_metrics.cpp", "currdump.cpp",
    "recloser.cpp", "sectionalizer.cpp", "emissions.cpp", "load_tracker.cpp",
    "triplex_load.cpp", "triplex_zipload.cpp", "impedance_dump.cpp",
    "vfd.cpp", "pole.cpp", "pole_configuration.cpp", "pole_mount.cpp",
    "building.cpp", "industrial.cpp", "agricultural.cpp",
    "public_service.cpp", "ductbank.cpp", "zipload.cpp")
"""Files in the order `init()` (`init.cpp`) registers their classes (one
`new CLASS(module)` per file; `link_object` is in `link.cpp`, `switch_object`
in `switch_object.cpp`)"""

def strip_comments(text:str) -> str:
    """C source without comments (strings kept)"""
    out, i = [], 0
    while i < len(text):
        if text.startswith("//", i):
            j = text.find("\n", i)
            i = len(text) if j < 0 else j
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            i = len(text) if j < 0 else j + 2
        elif text[i] == '"':
            j = i + 1
            while j < len(text) and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            out.append(text[i:j+1])
            i = j + 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)

def _condition(expr:str, macros:dict[str,int|None]) -> bool:
    """Value of the expression of an `#if` or `#elif`: `defined(NAME)`,
    names (a macro's value, 1 for a macro defined without one, 0 for an
    undefined name), integers, comparisons, `!`, `&&`, and `||`; an
    expression that cannot be read is false"""
    expr = re.sub(r"\bdefined\s*\(\s*(\w+)\s*\)|\bdefined\s+(\w+)",
        lambda m: "1" if (m.group(1) or m.group(2)) in macros else "0", expr)
    expr = re.sub(r"\b([A-Za-z_]\w*)\b",
        lambda m: str(1 if macros.get(m.group(1), 0) is None else macros.get(m.group(1), 0)), expr)
    expr = expr.replace("&&", " and ").replace("||", " or ")
    expr = re.sub(r"!(?!=)", " not ", expr)
    try:
        return bool(eval(expr, {"__builtins__": {}}, {})) # pylint: disable=eval-used
    except Exception: # pylint: disable=broad-exception-caught
        return False

def preprocess(text:str, macros:dict[str,int|None]) -> str:
    """C source with the lines that the conditional directives (`#if`,
    `#ifdef`, `#ifndef`, `#elif`, `#else`, `#endif`) exclude removed, for
    the macros `macros` (name: integer value, or `None` when defined without
    one); a name not in `macros` is not defined, so `#if 0` blocks and
    `#ifdef SUPPORT_OUTAGES` blocks are removed"""
    out = []
    stack: list[tuple[bool,bool]] = [] # (this branch active, some branch taken)
    def active() -> bool:
        return all(x[0] for x in stack)
    for line in text.splitlines(keepends=True):
        match = re.match(r"\s*#\s*(ifdef|ifndef|if|elif|else|endif)\b(.*)", line)
        if not match:
            if active():
                out.append(line)
            continue
        directive, rest = match.group(1), match.group(2).strip()
        if directive in ("ifdef", "ifndef"):
            name = rest.split()[0] if rest else ""
            value = (name in macros) == (directive == "ifdef")
            stack.append((value, value))
        elif directive == "if":
            value = _condition(rest, macros)
            stack.append((value, value))
        elif directive == "elif" and stack:
            taken = stack[-1][1]
            value = not taken and _condition(rest, macros)
            stack[-1] = (value, taken or value)
        elif directive == "else" and stack:
            stack[-1] = (not stack[-1][1], True)
        elif directive == "endif" and stack:
            stack.pop()
        out.append("\n") # keep the line count
    return "".join(out)

def macros_defined(texts:list[str]) -> dict[str,int|None]:
    """Macros that the files `#define` outside include guards: name and
    integer value, or `None` without one; include guards (`_H`, `_H_`
    names) and macros with arguments are left out"""
    found: dict[str,int|None] = {}
    for text in texts:
        for name, value in re.findall(r"^\s*#\s*define\s+([A-Za-z_]\w*)(?![\w(])[ \t]*([^\n]*)", text, re.M):
            if re.search(r"_H_?$", name):
                continue
            value = value.strip()
            found[name] = int(value, 0) if re.fullmatch(r"-?(?:0[xX][0-9a-fA-F]+|\d+)", value) else None
    return found

def call_args(text:str, start:int) -> tuple[list[str],int]:
    """Top-level comma-separated arguments of the call whose `(` is at
    `start`, and the index after its `)`"""
    depth, args, current, i = 0, [], [], start
    while i < len(text):
        char = text[i]
        if char == '"':
            j = i + 1
            while text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            current.append(text[i:j+1])
            i = j + 1
            continue
        if char == "(":
            depth += 1
            if depth == 1:
                i += 1
                continue
        elif char == ")":
            depth -= 1
            if depth == 0:
                args.append("".join(current).strip())
                return args, i + 1
        elif char == "," and depth == 1:
            args.append("".join(current).strip())
            current = []
            i += 1
            continue
        current.append(char)
        i += 1
    raise ValueError("unbalanced call")

def expand_macros(text:str) -> str:
    """C source with the function-like macros it defines (`#define
    NAME(A,B) body`, on one line, as `building.cpp`'s `PUBLISH()`) expanded
    where it uses them, with `#A` stringified and `##` pasted, and every
    `#define` and `#undef` line removed (so they do not end up inside the
    arguments of a publish call)"""
    macros = {}
    for name, params, body in re.findall(r"^[ \t]*#[ \t]*define[ \t]+([A-Za-z_]\w*)\(([^)]*)\)[ \t]*([^\n]*)", text, re.M):
        macros[name] = ([x.strip() for x in params.split(",") if x.strip()], body.strip())
    text = re.sub(r"^[ \t]*#[ \t]*(?:define|undef)\b[^\n]*", "", text, flags=re.M)
    for name, (params, body) in macros.items():
        pattern = re.compile(rf"\b{name}\s*\(")
        while (match := pattern.search(text)):
            args, end = call_args(text, match.end() - 1)
            values = dict(zip(params, args))
            def substitute(found:re.Match, values:dict[str,str]=values) -> str: # pylint: disable=dangerous-default-value
                if found.group(1): # #PARAM
                    return '"' + values.get(found.group(1), found.group(1)).replace('"', '\\"') + '"'
                return values.get(found.group(2), found.group(2))
            expanded = re.sub(r"(?<!#)#\s*([A-Za-z_]\w*)|\b([A-Za-z_]\w*)\b", substitute, body)
            expanded = re.sub(r"\s*##\s*", "", expanded)
            text = text[:match.start()] + expanded + text[end:]
    return text

def unquote(arg:str) -> str:
    """Text of a C string literal (adjacent literals joined)"""
    parts = re.findall(r'"((?:[^"\\]|\\.)*)"', arg)
    return "".join(parts).encode().decode("unicode_escape")

def constants(texts:list[str]) -> dict[str,int]:
    """Integer constants of `#define NAME value` and `enum {...}`"""
    values: dict[str,int] = {}
    def evaluate(expr:str) -> int|None:
        expr = re.sub(r"\((?:enumeration|set|int\w*|unsigned\w*|long)\)", "", expr).strip()
        expr = re.sub(r"\b(0[xX][0-9a-fA-F]+|\d+)[uUlL]*\b", r"\1", expr)
        names = re.findall(r"[A-Za-z_]\w*", re.sub(r"\b0[xX][0-9a-fA-F]+\b", "", expr))
        if any(name not in values for name in names) or not re.fullmatch(r"[\w\s()|&<>+\-*~^]+", expr):
            return None
        try:
            return int(eval(expr, {"__builtins__": {}}, dict(values))) # pylint: disable=eval-used
        except Exception: # pylint: disable=broad-exception-caught
            return None
    for _ in range(3): # constants may refer to later ones
        for text in texts:
            for name, expr in re.findall(r"^\s*#define\s+([A-Za-z_]\w*)[ \t]+([^\n]+)", text, re.M):
                value = evaluate(expr)
                if value is not None:
                    values[name] = value
            for body in re.findall(r"\benum\b[^{;]*\{([^}]*)\}", text):
                last = -1
                for item in body.split(","):
                    item = item.strip()
                    if not item:
                        continue
                    name, _, expr = item.partition("=")
                    name = name.strip()
                    value = evaluate(expr) if expr else last + 1
                    if value is None:
                        break
                    values[name] = last = value
    return values

def publish(args:list[str], consts:dict[str,int]) -> list[dict]:
    """Properties of the arguments of a `gl_publish_variable()` call"""
    # pylint: disable=too-many-branches
    props: list[dict] = []
    i = 1 # args[0] is the class
    while i < len(args):
        token = args[i]
        if token in ("NULL", "0", ""):
            break
        match = re.fullmatch(r"PT_(\w+)", token)
        if match and match.group(1) in PROPERTY_TYPES:
            name = unquote(args[i+1])
            unit = None
            if "[" in name:
                name, unit = name[:-1].split("[", 1)
            props.append({"name": name, "type": match.group(1), "unit": unit, "flags": [],
                "keywords": {}, "default": None, "description": None})
            i += 3
            continue
        if token == "PT_INHERIT":
            props.append({"inherit": unquote(args[i+1])})
            i += 2
            continue
        prop = props[-1]
        if token in FLAG_OPTIONS:
            if FLAG_OPTIONS[token] not in prop["flags"]: # flags are a set
                prop["flags"].append(FLAG_OPTIONS[token])
            i += 1
        elif token == "PT_DESCRIPTION":
            # class_define_map() sets the property's description, so one
            # that follows a PT_KEYWORD (a keyword's description in the
            # source) replaces it: the last one is published
            prop["description"] = unquote(args[i+1])
            i += 2
        elif token == "PT_DEFAULT":
            prop["default"] = unquote(args[i+1])
            i += 2
        elif token == "PT_UNITS":
            prop["unit"] = unquote(args[i+1])
            i += 2
        elif token == "PT_KEYWORD":
            expr = re.sub(r"\((?:enumeration|set|int\w*)\)", "", args[i+2]).strip()
            value = consts.get(expr)
            if value is None and re.fullmatch(r"0[xX][0-9a-fA-F]+|\d+", expr):
                value = int(expr, 0)
            prop["keywords"][unquote(args[i+1])] = value
            i += 3
        elif token in ("PT_ACCESS", "PT_SIZE", "PT_FLAGS", "PT_EXTEND", "PT_EXTENDBY"):
            i += 2
        else:
            raise ValueError(f"unknown publish option {token!r} after {prop['name']}")
    return props

def passconfig(arg:str, text:str) -> list[str]:
    """Pass configuration flags of the `gl_register_class()` argument
    `arg`, with the variables it names (`passconfig|PC_AUTOLOCK`, as
    `motor.cpp`) resolved from their initialization in `text`; `PC_NOSYNC`
    is 0, so it is not a flag"""
    flags = []
    for name in re.findall(r"[A-Za-z_]\w*", arg):
        if name.startswith("PC_"):
            found = [name]
        elif (init := re.search(rf"\b{name}\s*=\s*([^;]*);", text)):
            found = re.findall(r"PC_\w+", init.group(1))
        else:
            found = []
        flags.extend(x[3:] for x in found if x != "PC_NOSYNC" and x[3:] not in flags)
    return flags

def includes(texts:dict[str,str], file:str) -> list[str]:
    """`file` and the module files it includes (`#include "x.h"`),
    recursively, includes first"""
    found: list[str] = []
    def visit(name:str) -> None:
        if name in found or name not in texts:
            return
        found.append(name) # before the visit: include cycles
        for other in re.findall(r'^[ \t]*#[ \t]*include[ \t]*"([^"]+)"', texts[name], re.M):
            visit(os.path.basename(other))
    visit(file)
    return list(reversed(found))

def extract(gridlabd:str, commit:str|None=None) -> dict:
    """Classes of `gridlabd/module/MODULE` as a JSON-ready dict"""
    # pylint: disable=too-many-locals
    folder = os.path.join(gridlabd, "module", MODULE)
    texts = {}
    for path in sorted(glob.glob(os.path.join(folder, "*.cpp")) + glob.glob(os.path.join(folder, "*.h"))):
        with open(path, encoding="utf-8", errors="replace") as fh:
            texts[os.path.basename(path)] = strip_comments(fh.read())
    macros = macros_defined(list(texts.values()))
    texts = {name: preprocess(text, macros) for name, text in texts.items()}
    every = constants(list(texts.values()))
    classes: dict[str,dict] = {}
    for file in ORDER:
        # the constants a file sees: those of its own includes override
        # those of the other files (enum names such as MANUAL repeat)
        consts = dict(every)
        consts.update(constants([texts[x] for x in includes(texts, file)]))
        own = [x for x in (file.replace(".cpp", ".h"), file) if x in texts]
        consts.update(constants([texts[x] for x in own]))
        text = expand_macros(texts[file])
        events = []
        for match in re.finditer(r"\b(?:gl_register_class|gld_class::create)\s*\(", text):
            events.append((match.start(), "register", match.end() - 1))
        for match in re.finditer(r"\bgl_publish_variable\s*\(", text):
            events.append((match.start(), "publish", match.end() - 1))
        for match in re.finditer(r"\bPUBLISH_STRUCT\s*\(\s*\w+\s*,\s*(\w+)\s*,\s*(\w+)\s*\)", text):
            events.append((match.start(), "struct", match))
        current: list[dict]|None = None # properties of the class being read
        for _, kind, data in sorted(events, key=lambda x: x[0]):
            if kind == "register":
                args, end = call_args(text, data)
                name = unquote(args[1])
                trl = re.search(r"->\s*trl\s*=\s*(TRL_\w+)", text[end:end+400])
                classes[name] = {
                    "parent": None,
                    "passconfig": passconfig(args[3], text),
                    # class_register() zeroes the class: TRL_UNKNOWN unless set
                    "trl": TRL[trl.group(1)] if trl else 0,
                    "properties": [],
                }
                current = classes[name]["properties"]
            elif kind == "publish" and current is not None:
                args, _ = call_args(text, data)
                for prop in publish(args, consts):
                    if "inherit" in prop: # PT_INHERIT: the parent class
                        classes[name]["parent"] = prop["inherit"]
                    else:
                        current.append(prop)
            elif kind == "struct" and current is not None:
                current.append({"name": data.group(2), "type": data.group(1),
                    "unit": None, "flags": [], "keywords": {}, "default": None, "description": None})
    return {
        "source": {
            "repository": "https://github.com/arras-energy/gridlabd",
            "commit": commit,
            "files": [f"module/{MODULE}/{x}" for x in ORDER],
        },
        "classes": classes,
    }

def main(gridlabd:str, commit:str|None=None) -> int:
    """Write the JSON to standard output"""
    json.dump(extract(gridlabd, commit), sys.stdout, indent=1)
    sys.stdout.write("\n")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        sys.exit(2)
    sys.exit(main(*sys.argv[1:3]))
