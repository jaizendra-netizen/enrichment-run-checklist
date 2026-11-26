import argparse, json, sys
from .steps import STEPS
from .audit import audit


def markdown(done=()):
    out = ["# Data enrichment run", ""]
    for n, title, q in STEPS:
        out.append("- [%s] **%02d %s** - %s" % ("x" if n in done else " ", n, title, q))
    return "\n".join(out)


def main(argv=None):
    p = argparse.ArgumentParser(prog="enrichment-checklist")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("show", help="print the checklist")
    s.add_argument("--done", default="", help="comma-separated step numbers already finished, e.g. 1,2,3")
    s.add_argument("--json", action="store_true")
    a = sub.add_parser("audit", help="audit an output CSV (domain,email,excluded,exclusion_reason)")
    a.add_argument("csv")
    args = p.parse_args(argv)
    try:
        if args.cmd == "show":
            done = {int(x) for x in args.done.split(",") if x.strip()}
            if args.json:
                print(json.dumps([{"step": n, "title": t, "check": q, "done": n in done} for n, t, q in STEPS], indent=2))
            else:
                print(markdown(done))
            return 0
        issues, n = audit(args.csv)
        for row, kind, msg in issues:
            print("row %d  %-24s %s" % (row, kind, msg))
        print("%d rows audited, %d issue(s)" % (n, len(issues)))
        return 1 if issues else 0
    except (ValueError, OSError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
