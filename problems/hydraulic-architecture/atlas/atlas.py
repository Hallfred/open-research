"""Small single-runner grammar. Standard library only. See protocol.md."""
import argparse
import csv
from collections import Counter
from datetime import datetime, timezone
import hashlib
from itertools import product
import json
import math
from pathlib import Path
import platform
import subprocess
import time
import tracemalloc

ROOT = Path(__file__).resolve().parent
BASE = "9682ecdc77ac5754a5053a81fb3f603ad1332830"
VERSION = "0.1"
# Key -> description, output interface, occupies the full admission ring.
FEEDS = {
    "J": ("Sector jet", "open", False),
    "G": ("Sector guide", "filled", False),
    "D": ("Sector duct", "filled", False),
    "A": ("Annular guide", "filled", True),
    "B": ("Annular duct", "filled", True),
}
ROUTES = ("Axial", "Inward to axial", "Tangential", "Double crossing")
RECEIVERS = {"Catch": "open", "Diffuser": "filled", "Pending": None}
REASONS = {
    "R1": "A full annulus leaves no room for a second feed on this ring.",
    "R2": "At least one feed and the runner declare different inlet conditions.",
    "R3": "Both open stations are at ambient pressure. Their static drop must be zero.",
    "R4": "The receiver and the runner declare different outlet conditions.",
}
PASS, WAIT, FAIL = "Compatibility-screened", "unassessed", "excluded"

def make_record(feeds, port, drop, route, receiver):
    codes = []
    if len(feeds) > 1 and any(FEEDS[x][2] for x in feeds):
        codes.append("R1")
    if any(FEEDS[x][1] != port for x in feeds):
        codes.append("R2")
    if drop == "positive" and port == "open":
        codes.append("R3")
    if RECEIVERS[receiver] not in (None, port):
        codes.append("R4")
    status = FAIL if codes else WAIT if RECEIVERS[receiver] is None else PASS
    key = "-".join(("".join(sorted(feeds)), port[0], drop[0],
                    str(ROUTES.index(route)+1), receiver[0])).upper()
    return dict(key=key, feeds="".join(feeds), port=port, drop=drop,
                route=route, receiver=receiver, status=status,
                codes="+".join(codes), physics=WAIT)

def generate():
    for n in (1, 2):
        for feeds in product(FEEDS, repeat=n):
            for args in product(("open", "filled"), ("zero", "positive"), ROUTES, RECEIVERS):
                yield make_record(feeds, *args)

def graph(row):
    """Directed multibranch topology. Parallel feeds get distinct node ids."""
    nodes = {"0": "Supply"}
    edges = []
    for i, feed in enumerate(sorted(row["feeds"])):
        name = "1" + chr(ord("a")+i)
        nodes[name] = FEEDS[feed][0]
        edges.extend([("0", name), (name, "2")])
    nodes["2"] = row["route"]
    nodes["3"] = row["receiver"]
    edges.append(("2","3"))
    return dict(nodes=nodes, edges=edges)

def summarize(rows):
    counts = Counter(r["status"] for r in rows)
    representatives = {r["key"]:r for r in rows}
    unique = Counter(r["status"] for r in representatives.values())
    relaxed = sum(r["receiver"] != "Pending" and r["codes"] in ("", "R1")
                  for r in representatives.values())
    return dict(raw=len(rows), counts=dict(counts), unique=dict(unique),
                duplicate_passes=counts[PASS]-unique[PASS],
                reasons={c:sum(c in r["codes"] for r in rows) for c in REASONS},
                overlaps=sum("+" in r["codes"] for r in rows), relaxed=relaxed)

def speeds(rpm, Q, H, g=9.82):
    """Trivedi et al. (2016) Eq. 1 uses rev/s. Our sigma uses radians/s."""
    if not all(math.isfinite(x) and x > 0 for x in (rpm, Q, H, g)):
        raise ValueError("Positive finite rpm, flow, head and gravity required")
    return {"n_q": rpm*math.sqrt(Q)/H**0.75,
            "N_QE": rpm/60*math.sqrt(Q)/(g*H)**0.75,
            "sigma": rpm*math.pi/30*math.sqrt(Q)/(g*H)**0.75}

def reference():
    # Source figures rounded as printed. Power is deliberately not a model input.
    for kind, rpm, Q, H in (("Model",335,0.2,12), ("Prototype",375,31,377)):
        yield dict(kind=kind, rpm=rpm, Q=Q, H=H, g=9.82, **speeds(rpm, Q, H))

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def write_json(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2)+"\n",
                 encoding="utf-8", newline="")

def source_revision():
    """Record the revision when available. File hashes also cover local edits."""
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--verify", "HEAD"], cwd=ROOT,
            text=True, stderr=subprocess.DEVNULL, timeout=3
        ).strip()
    except (OSError, subprocess.SubprocessError):
        return None


def build(out):
    tracemalloc.start()
    start = time.perf_counter()
    out.mkdir(exist_ok=True, parents=True)
    rows = list(generate())
    stats = summarize(rows)
    with (out/"encodings.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    forms = {}
    for r in rows:
        if r["key"] not in forms:
            forms[r["key"]] = dict(r, feeds="".join(sorted(r["feeds"])),
                                    graph=graph(r), encodings=[])
        forms[r["key"]]["encodings"].append(r["feeds"])
    data = dict(version=VERSION, feeds=FEEDS, routes=ROUTES, reasons=REASONS,
                stats=stats, forms=list(forms.values()), reference=list(reference()))
    write_json(out/"catalogue.json", data)
    # Render directly from the actual exported bytes, with no network fetch.
    ident = digest(out/"catalogue.json")
    template = (ROOT/"view.html").read_text(encoding="utf-8")
    payload = json.dumps(json.loads((out/"catalogue.json").read_bytes()), ensure_ascii=False,
                         separators=(",",":")).replace("<",r"\u003c")
    page = template.replace("__PAYLOAD__",payload).replace("__DIGEST__",ident)
    (out/"Hydraulic-Atlas.html").write_text(page, encoding="utf-8", newline="")
    elapsed = time.perf_counter()-start
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    files = ("catalogue.json","encodings.csv","Hydraulic-Atlas.html")
    write_json(out/"run.json",dict(
        run_id=ident[:16], utc_finished=datetime.now(timezone.utc).isoformat(),
        brief_revision=BASE, source_revision=source_revision(),
        grammar=VERSION, model="no hydraulic evaluation", seed=None,
        units="counts. Reference only uses rpm, m³/s, m and m/s².",
        settings="Exhaustive one or two feeds, single shared annulus. See protocol.md.",
        software=platform.python_version(), system=platform.system(), machine=platform.machine(),
        wall_seconds_excluding_manifest=elapsed, peak_traced_python_bytes=peak,
        sha256={name:digest(out/name) for name in files},
        sources_sha256={name:digest(ROOT/name) for name in ("atlas.py", "protocol.md", "view.html")},
        summary=stats))
    return stats

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=ROOT/"output")
    print(json.dumps(build(p.parse_args().out),indent=2))
