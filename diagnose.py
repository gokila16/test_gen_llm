import understand

PROJECT = r"C:\Users\Harini\Documents\thesis_research\PDFBOX-v5\pdfbox\src\main\main.und"

db = understand.open(PROJECT)

# show entity kinds present
kinds = {}
for ent in db.ents():
    k = ent.kindname()
    kinds[k] = kinds.get(k, 0) + 1
for k in sorted(kinds, key=kinds.get, reverse=True)[:30]:
    print("{:6d}  {}".format(kinds[k], k))

print("---packages---")
for ent in db.ents("Java Package"):
    print(ent.longname())

print("---first 5 methods, parents and refs---")
ms = list(db.ents("Java Method ~Unknown ~Unresolved"))
for ent in ms[:5]:
    print()
    print("METHOD:", ent.longname(), "| kind:", ent.kindname())
    p = ent.parent()
    chain = []
    while p:
        chain.append("{} [{}]".format(p.longname(), p.kindname()))
        p = p.parent()
    print("  parent chain:", chain)
    print("  ref kinds on method:")
    for r in ent.refs():
        print("    ", r.kindname(), "->", r.ent().longname(), "[", r.ent().kindname(), "]")
        # only first few
    defin = ent.ref("Definein, Java Definein")
    print("  defin:", defin)
    if defin and defin.file():
        f = defin.file()
        print("  file:", f.longname())
        for r in f.refs():
            if "Package" in r.kindname() or "package" in r.kindname().lower():
                print("    file ref:", r.kindname(), "->", r.ent().longname())

db.close()
