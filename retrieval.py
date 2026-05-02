from pathlib import Path

from utils import clean, read_csv, tokens


def load_examples(path):
    if not path or not Path(path).exists():
        return []
    return read_csv(path)


def load_corpus(corpus_dir):
    if not corpus_dir:
        return []

    root = Path(corpus_dir)
    if not root.exists():
        return []

    docs = []
    for path in root.rglob("*"):
        if path.suffix.lower() not in {".txt", ".md", ".csv", ".html"}:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        docs.append({"title": path.stem, "path": str(path), "text": clean(text)})

    return docs


def best_example(issue, subject, company, examples):
    query = tokens(f"{issue} {subject} {company}")
    best = None
    best_score = 0

    for row in examples:
        if clean(row.get("Company")).lower() != clean(company).lower():
            continue

        doc_tokens = tokens(
            f"{row.get('Issue', '')} {row.get('Subject', '')} {row.get('Product Area', '')}"
        )
        if not doc_tokens:
            continue

        score = len(query & doc_tokens) / max(1, len(query | doc_tokens))
        if score > best_score:
            best = row
            best_score = score

    return best, best_score


def best_doc(issue, subject, company, docs):
    query = tokens(f"{issue} {subject} {company}")
    best = None
    best_score = 0

    for doc in docs:
        doc_tokens = tokens(f"{doc['title']} {doc['path']} {doc['text'][:5000]}")
        if not doc_tokens:
            continue

        score = len(query & doc_tokens) / max(1, len(query | doc_tokens))
        if score > best_score:
            best = doc
            best_score = score

    return best, best_score
