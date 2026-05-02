from utils import clean


def response_for(company, area, request_type, text, example, example_score, doc, doc_score):
    company_name = clean(company).lower()
    ticket = text.lower()

    if company_name == "hackerrank":
        return hackerrank_response(area, ticket, example, example_score, doc, doc_score)
    if company_name == "claude":
        return claude_response(ticket)
    if company_name == "visa":
        return visa_response(ticket)

    return "Escalate to a human"


def hackerrank_response(area, ticket, example, example_score, doc, doc_score):
    if "apply tab" in ticket:
        return "Please check whether you are signed in to the correct HackerRank account and whether the feature is available for that page. If the Apply tab is still missing after refreshing and trying another browser, share the page URL and account details with support for review."
    if "submissions" in ticket and "challenges" in ticket:
        return "This looks like a platform-wide submissions problem. Please try refreshing, clearing browser cache, and testing another browser or network. If submissions still fail across all challenges, share timestamps, challenge links, error messages, and browser details with support."
    if "compatible" in ticket or "zoom connectivity" in ticket:
        return "For compatibility-check issues, retry from a supported browser, allow camera/microphone/screen-sharing permissions, disable VPN or restrictive firewalls, and check Zoom connectivity on the same network. If the check still fails, contact the test owner or support with screenshots and system details."
    if "inactivity" in ticket:
        return "HackerRank interview sessions can time out when participants appear inactive. Ask your HackerRank admin or support contact to review the interview inactivity settings and provide examples with timestamps so the configuration can be checked."
    if "remove an interviewer" in ticket or "remove them" in ticket:
        return "To remove a user from a HackerRank hiring account, an admin should open the user management area, find the user, and use the available remove/deactivate option. If the option is missing, confirm your admin permissions and escalate to HackerRank support."
    if "certificate" in ticket:
        return "For certificate name corrections, verify the name on your HackerRank profile first. If the certificate has already been issued with the wrong name, contact support with the certificate link, correct name, and account email so they can review it."
    if "resume builder" in ticket:
        return "If Resume Builder is unavailable, refresh the page, try another browser, and check whether the issue occurs on a different network. If it continues, share screenshots, timestamps, and your account email with support."

    if doc and doc_score >= 0.05:
        return (
            "Based on the matching support documentation, this appears to be a HackerRank "
            f"{area or 'support'} issue. Please follow the documented troubleshooting steps in "
            f"{doc['title']} and share screenshots, timestamps, affected account details, and any "
            "error messages with support if the issue continues."
        )

    if example and example_score >= 0.18:
        return clean(example.get("Response"))

    return "I can help with general HackerRank product guidance, but this ticket does not match enough support documentation to answer safely. Please share the exact page, error message, timestamps, and account context so support can review it."


def claude_response(ticket):
    if "crawl" in ticket:
        return "To ask Claude not to crawl your website, configure your site's crawler controls such as robots.txt for the relevant Anthropic/Claude crawler user agents. After updating the site controls, allow time for crawlers to pick up the change."
    if "data to improve" in ticket:
        return "Claude data-use settings depend on the product and account configuration. Review your data controls in the Claude settings or admin console. If you need confirmation for your workspace, contact Claude support with the workspace details."
    if "lti" in ticket:
        return "For Claude LTI setup, use the education or admin setup flow for your institution and have the authorized administrator configure the LTI key. If you do not have admin access, escalate to your institution's administrator or Claude support."

    return "This Claude ticket needs more account or system context than the provided corpus supports. Please collect timestamps, request IDs, workspace details, and error messages for human support."


def visa_response(ticket):
    if "dispute a charge" in ticket:
        return "To dispute a Visa card charge, contact the bank or financial institution that issued your Visa card. They can review the transaction, explain dispute options, and start any required chargeback process."
    if "cash" in ticket:
        return "If you need cash using a Visa card, check whether your card supports cash advances or ATM withdrawals and contact your card issuer for limits, fees, and PIN help."
    if "minimum" in ticket:
        return "Merchant minimum-purchase rules can depend on local law and merchant policy. For a specific Visa card acceptance issue, contact your card issuer or Visa support with the merchant name, location, and transaction details."

    return "For Visa account, card, fraud, or merchant issues, contact the financial institution that issued your card. They have access to your account and can take action."
