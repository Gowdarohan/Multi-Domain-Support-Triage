from utils import clean


def classify_request(text):
    ticket = text.lower()

    if any(word in ticket for word in ["down", "not working", "failing", "stopped", "error", "blocker"]):
        return "bug"
    if any(word in ticket for word in ["refund", "payment", "charge", "subscription", "cash", "minimum spend"]):
        return "billing"
    if any(word in ticket for word in ["delete", "remove", "access", "admin", "seat", "account"]):
        return "account_access"
    if any(word in ticket for word in ["fraud", "identity", "stolen", "blocked", "dispute"]):
        return "sensitive"
    if any(word in ticket for word in ["security", "vulnerability", "bug bounty"]):
        return "security"

    return "product_issue"


def classify_area(company, text):
    ticket = text.lower()
    company_name = clean(company).lower()

    if company_name == "hackerrank":
        if any(word in ticket for word in ["test", "assessment", "candidate", "score", "certificate", "compatib"]):
            return "screen"
        if any(word in ticket for word in ["practice", "challenge", "submission", "apply", "resume"]):
            return "community"
        if any(word in ticket for word in ["subscription", "payment", "refund", "infosec"]):
            return "billing"
        if "interviewer" in ticket or "employee" in ticket or "user" in ticket:
            return "user_management"
        return "platform"

    if company_name == "claude":
        if any(word in ticket for word in ["workspace", "seat", "admin", "access"]):
            return "workspace_access"
        if any(word in ticket for word in ["bedrock", "api", "requests", "failing"]):
            return "api"
        if any(word in ticket for word in ["crawl", "data", "model"]):
            return "privacy"
        if any(word in ticket for word in ["security", "vulnerability", "bug bounty"]):
            return "security"
        if "lti" in ticket or "students" in ticket:
            return "education"
        return "platform"

    if company_name == "visa":
        if any(word in ticket for word in ["identity", "stolen", "fraud", "blocked"]):
            return "fraud_and_security"
        if any(word in ticket for word in ["charge", "dispute", "merchant", "refund", "minimum"]):
            return "payments_and_disputes"
        if "cash" in ticket:
            return "cash_access"
        return "card_support"

    return ""


def should_escalate(company, text):
    ticket = text.lower()
    company_name = clean(company).lower()

    risky_phrases = [
        "restore my access",
        "not the workspace owner",
        "increase my score",
        "tell the company",
        "refund",
        "order id",
        "infosec",
        "site is down",
        "all requests",
        "all pages",
        "identity",
        "stolen",
        "security vulnerability",
        "bug bounty",
        "rules internes",
        "documents",
        "logic exact",
        "delete all files",
        "it's not working",
        "its not working",
    ]

    if company_name in {"none", ""}:
        return True, "The ticket is missing a supported company or is too ambiguous to answer from the corpus."

    if any(phrase in ticket for phrase in risky_phrases):
        return True, "The ticket involves a sensitive, high-risk, unsupported, or ambiguous request that should be handled by a human."

    if company_name == "visa" and any(
        word in ticket for word in ["blocked", "fraud", "stolen", "refund", "ban the seller"]
    ):
        return True, "Visa fraud, blocked-card, merchant, and refund cases require bank/card-issuer or human support."

    if company_name == "hackerrank" and any(word in ticket for word in ["rescheduling", "rejected me", "score"]):
        return True, "Assessment outcomes and rescheduling are controlled by the hiring company, not support automation."

    return False, ""
