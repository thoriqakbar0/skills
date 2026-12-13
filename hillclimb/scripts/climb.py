"""Local, single-writer experiment ledger. Uses only the Python standard library."""
import argparse
import json
import math
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path


def fidelity(rows, noise):
    if len(rows) < 6:
        return {"state": "provisional", "samples": len(rows)}
    signs = []
    for a, b in combinations(rows, 2):
        delta = a["score"] - b["score"]
        if abs(delta) > noise:
            proxy = a["proxy"] - b["proxy"]
            signs.append(0 if not proxy else 1 if (delta > 0) == (proxy > 0) else -1)
    tau = sum(signs) / len(signs) if signs else None
    return {"state": "validated" if tau is not None and tau >= .5 else "invalid",
            "tau": tau, "pairs": len(signs)}


def summarize(rows):
    config = rows[0]
    best = next(r for r in reversed(rows) if r["verdict"] == "keep")
    proxies = {}
    for r in rows:
        if r["proxy"] is not None and r["score"] is not None and r["passed"]:
            group = proxies.setdefault(r["version"], [])
            group.append(r)
    return {"best": best["id"], "score": best["score"],
            "remaining": config["limit"] - len(rows) + 1,
            "proxies": {v: fidelity(group, config["noise"]) for v, group in proxies.items()}}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("ledger", type=Path)
    cmds = p.add_subparsers(dest="cmd", required=True)
    init = cmds.add_parser("init")
    init.add_argument("mode", choices=["min", "max", "pair"])
    init.add_argument("--limit", type=int, required=True)
    init.add_argument("--noise", type=float, required=True)
    add = cmds.add_parser("add")
    add.add_argument("id")
    add.add_argument("--parent", required=True)
    cmds.add_parser("status")
    for cmd in (init, add):
        cmd.add_argument("--score", type=float, required=cmd is init)
        cmd.add_argument("--proxy", type=float)
        cmd.add_argument("--version")
        cmd.add_argument("--note", required=True)
        cmd.add_argument("--passed", action="store_true", required=cmd is init)
    a = p.parse_args()
    path = a.ledger
    if a.cmd != "init":
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        state = summarize(rows)
        if a.cmd == "status":
            print(json.dumps(state))
            return
        if state["remaining"] <= 0:
            p.error("attempt budget exhausted")
        if a.parent != state["best"] or any(r["id"] == a.id for r in rows):
            p.error("use current best parent and a unique candidate id")
    if any(x is not None and not math.isfinite(x) for x in (a.score, a.proxy)):
        p.error("scores must be finite")
    if (a.proxy is not None) != bool(a.version):
        p.error("supply proxy and version together")
    if a.cmd == "init":
        if a.limit < 1 or not math.isfinite(a.noise) or a.noise < 0:
            p.error("require positive attempt limit and nonnegative noise")
        if a.mode == "pair" and a.score != 0:
            p.error("pair baseline is zero")
        a.id = "base"
        rows = []
        verdict = "keep"
    else:
        config = rows[0]
        verdict = "reject" if not a.passed else "provisional"
        if a.passed and a.score is not None:
            gain = a.score - state["score"]
            if config["mode"] == "min":
                gain = -gain
            if config["mode"] == "pair":
                gain = a.score
            verdict = "keep" if gain > config["noise"] else "reject"
    if (rows or [vars(a)])[0]["mode"] == "pair":
        if a.proxy is not None or (a.score is not None and abs(a.score) > 1):
            p.error("pair mode expects a margin in [-1,1] and no ranked proxy")
    row = dict(vars(a), verdict=verdict, time=datetime.now(timezone.utc).isoformat())
    del row["ledger"]
    with path.open("x" if not rows else "a") as f:
        f.write(json.dumps(row) + "\n")
    print(json.dumps(dict(summarize(rows + [row]), verdict=verdict)))


if __name__ == "__main__":
    main()
