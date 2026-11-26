import os, tempfile, unittest
from enrichment_checklist import cli
from enrichment_checklist.steps import STEPS
from enrichment_checklist.audit import audit


def write(text):
    d = tempfile.mkdtemp()
    p = os.path.join(d, "out.csv")
    open(p, "w").write(text)
    return p


class T(unittest.TestCase):
    def test_eight_steps_in_order(self):
        self.assertEqual([s[0] for s in STEPS], list(range(1, 9)))

    def test_markdown_marks_done(self):
        md = cli.markdown({1, 3})
        self.assertIn("- [x] **01", md)
        self.assertIn("- [ ] **02", md)
        self.assertIn("- [x] **03", md)

    def test_audit_flags(self):
        p = write("domain,email,excluded,exclusion_reason\n"
                  "acme.test,a@acme.test,,\n"
                  "www.acme.test,b@other.test,,\n"
                  "rival.test,,yes,\n"
                  "ok.test,c@mail.ok.test,,\n")
        issues, n = audit(p)
        self.assertEqual(n, 4)
        kinds = sorted(i[1] for i in issues)
        self.assertEqual(kinds, ["duplicate_domain", "email_domain_mismatch", "excluded_without_reason"])

    def test_audit_needs_domain(self):
        with self.assertRaises(ValueError):
            audit(write("name\nx\n"))

    def test_cli_exit_codes(self):
        self.assertEqual(cli.main(["audit", write("domain\na.test\nb.test\n")]), 0)
        self.assertEqual(cli.main(["audit", write("domain\na.test\na.test\n")]), 1)


if __name__ == "__main__":
    unittest.main()
