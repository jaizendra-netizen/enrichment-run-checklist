"""Audit an enrichment output CSV against the gate rules (steps 5 and 7)."""
import csv


def _dom(s):
    s = (s or "").strip().lower()
    for p in ("https://", "http://"):
        if s.startswith(p):
            s = s[len(p):]
    s = s[4:] if s.startswith("www.") else s
    return s.split("/")[0]


def audit(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or "domain" not in rows[0]:
        raise ValueError("CSV needs at least a domain column (optional: email, excluded, exclusion_reason)")
    issues, seen = [], {}
    for n, r in enumerate(rows, start=2):
        d = _dom(r.get("domain"))
        excluded = (r.get("excluded") or "").strip().lower() in ("1", "true", "yes", "y")
        if excluded and not (r.get("exclusion_reason") or "").strip():
            issues.append((n, "excluded_without_reason", "excluded rows must carry a reason, never be silently dropped"))
        if not d:
            issues.append((n, "no_domain", "domain is empty"))
            continue
        if not excluded:
            if d in seen:
                issues.append((n, "duplicate_domain", "%s already kept on row %d" % (d, seen[d])))
            else:
                seen[d] = n
        em = (r.get("email") or "").strip().lower()
        if em and "@" in em and not excluded:
            ed = em.rsplit("@", 1)[1]
            if ed != d and not ed.endswith("." + d):
                issues.append((n, "email_domain_mismatch", "%s is not on %s: review as a possible alias before accepting" % (em, d)))
    return issues, len(rows)
