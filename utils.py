import csv
import re


OUTPUT_FIELDS = [
    "issue",
    "subject",
    "company",
    "response",
    "product_area",
    "status",
    "request_type",
    "justification",
]


def clean(value):
    return re.sub(r"\s+", " ", (value or "").strip())


def tokens(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def write_predictions(path, predictions):
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(predictions)
