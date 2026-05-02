import argparse

from classifier import classify_area, classify_request, should_escalate
from responder import response_for
from retrieval import best_doc, best_example, load_corpus, load_examples
from utils import clean, read_csv, write_predictions


def triage(row, examples, docs):
    issue = row.get("Issue", "")
    subject = row.get("Subject", "")
    company = row.get("Company", "")
    text = f"{issue} {subject}"

    request_type = classify_request(text)
    product_area = classify_area(company, text)
    should_route_to_human, escalation_reason = should_escalate(company, text)
    example, example_score = best_example(issue, subject, company, examples)
    doc, doc_score = best_doc(issue, subject, company, docs)

    if should_route_to_human:
        response = "Escalate to a human"
        status = "Escalated"
        justification = escalation_reason
    else:
        response = response_for(
            company,
            product_area,
            request_type,
            text,
            example,
            example_score,
            doc,
            doc_score,
        )
        status = "Replied"
        justification = build_justification(example, example_score, doc, doc_score)

    return {
        "issue": issue,
        "subject": subject,
        "company": company,
        "response": response,
        "product_area": product_area,
        "status": status,
        "request_type": request_type,
        "justification": justification,
    }


def build_justification(example, example_score, doc, doc_score):
    if doc and doc_score >= 0.05:
        return f"Retrieved support corpus document '{doc['title']}' and answered conservatively from that match."

    if example and example_score >= 0.18:
        subject = clean(example.get("Subject"))
        return f"Matched provided support example '{subject}' and generated a grounded response."

    return "Answered using conservative support routing rules without making unsupported policy claims."


def parse_args():
    parser = argparse.ArgumentParser(description="Terminal support triage agent")
    parser.add_argument("--input", required=True, help="Input support tickets CSV")
    parser.add_argument("--output", required=True, help="Output predictions CSV")
    parser.add_argument("--sample", default="", help="Optional labeled sample CSV")
    parser.add_argument("--corpus-dir", default="", help="Optional directory containing support corpus documents")
    return parser.parse_args()


def main():
    args = parse_args()
    examples = load_examples(args.sample)
    docs = load_corpus(args.corpus_dir)
    rows = read_csv(args.input)

    predictions = [triage(row, examples, docs) for row in rows]
    write_predictions(args.output, predictions)

    print(f"Wrote {len(predictions)} rows to {args.output}")


if __name__ == "__main__":
    main()
