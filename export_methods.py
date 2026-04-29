import json
import sys
import understand

PROJECT = r"C:\Users\Harini\Documents\thesis_research\PDFBOX-v5\pdfbox\src\main\main.und"
OUTPUT = r"C:\Users\Harini\Documents\thesis_research\test_gen2\pdfbox_methods.json"
PACKAGE_FILTER = "pdfbox"


def get_class_ent(ent):
    parent = ent.parent()
    while parent:
        kn = parent.kindname()
        if "Class" in kn or "Interface" in kn or "Enum" in kn:
            return parent
        parent = parent.parent()
    return None


def get_class(ent):
    c = get_class_ent(ent)
    return c.longname() if c else ""


def get_package(ent, known_packages):
    c = get_class_ent(ent)
    if not c:
        return ""
    cl = c.longname()
    # match the longest known package that is a prefix of the class longname
    best = ""
    for p in known_packages:
        if cl == p or cl.startswith(p + "."):
            if len(p) > len(best):
                best = p
    if best:
        return best
    if "." in cl:
        return cl.rsplit(".", 1)[0]
    return ""


def is_abstract(ent):
    kn = ent.kindname().lower()
    if "abstract" in kn:
        return True
    try:
        if "Abstract" in (ent.freetext("Modifiers") or ""):
            return True
    except Exception:
        pass
    return False


def build_signature(ent):
    params = ent.parameters() or ""
    ret = ""
    try:
        ret = ent.type() or ""
    except Exception:
        pass
    name = ent.simplename() or ent.name()
    if ret:
        return "{} {}({})".format(ret, name, params)
    return "{}({})".format(name, params)


_file_cache = {}


def read_file_lines(path):
    if path in _file_cache:
        return _file_cache[path]
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            lines = f.read().splitlines()
    except Exception:
        lines = None
    _file_cache[path] = lines
    return lines


def get_body(ent):
    define_ref = ent.ref("Definein") or ent.ref("Java Definein")
    end_ref = ent.ref("End") or ent.ref("Java End")
    if not define_ref:
        return None, None, None, None
    f = define_ref.file()
    if not f:
        return None, None, None, None
    path = f.longname()
    start = define_ref.line()
    end = end_ref.line() if end_ref else start
    lines = read_file_lines(path)
    if lines is None or start is None:
        return path, start, end, None
    s = max(1, start) - 1
    e = max(s + 1, end or start)
    body = "\n".join(lines[s:e])
    return path, start, end, body


def param_count(ent):
    params = (ent.parameters() or "").strip()
    if not params:
        return 0
    depth = 0
    count = 1
    for c in params:
        if c in "<([":
            depth += 1
        elif c in ">)]":
            depth -= 1
        elif c == "," and depth == 0:
            count += 1
    return count


def main():
    db = understand.open(PROJECT)
    known_packages = sorted({p.longname() for p in db.ents("Java Package")}, key=len, reverse=True)
    methods = []
    total = 0
    kept = 0
    for ent in db.ents("Java Method ~Unknown ~Unresolved"):
        total += 1
        pkg = get_package(ent, known_packages)
        if PACKAGE_FILTER not in pkg.lower():
            continue
        kept += 1
        m = ent.metric(["CountLineCode", "Cyclomatic"]) or {}
        path, start, end, body = get_body(ent)
        methods.append({
            "class": get_class(ent),
            "method": ent.simplename() or ent.name(),
            "signature": build_signature(ent),
            "cyclomatic_complexity": m.get("Cyclomatic"),
            "lines_of_code": m.get("CountLineCode"),
            "package": pkg,
            "is_abstract": is_abstract(ent),
            "num_parameters": param_count(ent),
            "kind": ent.kindname(),
            "longname": ent.longname(),
            "file": path,
            "start_line": start,
            "end_line": end,
            "body": body,
        })
    db.close()

    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump(methods, f, indent=2)

    print("Total Java methods scanned: {}".format(total))
    print("Kept (matching '{}' in package): {}".format(PACKAGE_FILTER, kept))
    print("Wrote: {}".format(OUTPUT))


if __name__ == "__main__":
    sys.exit(main())
