# enrichment-run-checklist

The eight steps of a data enrichment run as a checklist you can print, tick off and hand to a teammate, plus an **auditor** for the
one output file where mistakes cost the most. Python 3.8+, standard library only.

```bash
python -m enrichment_checklist show --done 1,2,3        # Markdown checklist, steps 1-3 ticked
python -m enrichment_checklist show --json
python -m enrichment_checklist audit enriched.csv        # columns: domain,email,excluded,exclusion_reason
```

The steps are: diagnose the source file, reuse first, enrich the company page, judge from the description, stack independent
gates, find people company first, run the email waterfall, sync to the CRM without duplicates. Each has a closing question.

`audit` applies the playbook's gate rules to your output: excluded rows must carry a reason (never silently deleted), kept
rows must not repeat a domain, and an email whose domain differs from the company domain is flagged for alias review rather than
accepted or discarded. Exit code 1 when anything is flagged.

## Test

```bash
python -m unittest discover -s tests
```

## Source of the steps

[Data Enrichment Playbook](https://www.onegtmlab.dev/growth-playbooks/data-enrichment), "The steps". MIT licensed.
