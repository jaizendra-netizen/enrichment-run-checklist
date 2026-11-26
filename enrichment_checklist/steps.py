"""The eight steps of the data enrichment playbook, in order, each with the question that closes it."""
STEPS = [
    (1, "Diagnose the source file", "Did you look at sorting, group markers and empty columns before spending anything?"),
    (2, "Reuse first", "Did you check whether each company or person is already stored, matched on the LinkedIn URL?"),
    (3, "Enrich the company page", "Is the complete raw payload stored, plus domain, description, industry and headcount in their own columns?"),
    (4, "Judge from the description", "Was the verdict made from the description (homepage only if it was too thin), not from the industry tag?"),
    (5, "Stack independent gates", "Are duplicates by domain, domain resolution, LinkedIn page, acquisitions, competitors and headcount floor all applied, with excluded rows marked by reason and never deleted?"),
    (6, "Find people company first", "Were people pulled by company and title, then names matched inside that pool?"),
    (7, "Run the email waterfall", "Pilot of 50 done; only addresses on the verified company domain accepted; every step logged against the row?"),
    (8, "Sync to the CRM without duplicates", "Companies first, then a domain-to-id map, then contacts, then a duplicate audit?"),
]
