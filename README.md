# Multi-Domain Support Triage

Terminal-based support triage for tickets from HackerRank, Claude, and Visa.

The program reads a CSV of support issues, classifies each ticket, decides whether it can be answered safely, and writes the final predictions to a new CSV.

## Input

The input file should contain these columns:

```csv
Issue,Subject,Company
```

## Output

The generated output file contains:

```csv
issue,subject,company,response,product_area,status,request_type,justification
```

`status` is either:

- `Replied`
- `Escalated`

## Project Structure

```text
code/
  triage_agent.py   Main command-line runner
  classifier.py     Request type, product area, and escalation rules
  retrieval.py      Sample/corpus loading and simple document matching
  responder.py      Domain-specific response generation
  utils.py          Shared CSV and text helpers
```

## Run

From inside the `code/` folder:

```powershell
python triage_agent.py --input "../support_issues/support_tickets.csv" --output "../output.csv" --sample "../support_issues/sample_support_tickets.csv"
```

Or from the project root:

```powershell
python code/triage_agent.py --input "support_issues/support_tickets.csv" --output "output.csv" --sample "support_issues/sample_support_tickets.csv"
```

If a support corpus folder is available, include it with `--corpus-dir`:

```powershell
python code/triage_agent.py --input "support_issues/support_tickets.csv" --output "output.csv" --sample "support_issues/sample_support_tickets.csv" --corpus-dir "data"
```

Replace the example paths with the actual locations of the ticket, sample, and corpus files.

## Approach

The triage flow is:

1. Read tickets from the input CSV.
2. Normalize ticket text for matching.
3. Classify the request type and product area.
4. Check escalation rules before generating any response.
5. Retrieve the closest matching sample or support document.
6. Generate a conservative response only when the ticket can be answered safely.
7. Write all predictions to the output CSV.

The escalation logic is intentionally cautious. It routes sensitive or unsupported cases to a human, including account access, assessment score changes, payment/refund requests, fraud or identity theft, security vulnerability reports, unclear outages, and prompt-injection style requests.
