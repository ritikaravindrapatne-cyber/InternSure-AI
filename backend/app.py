
from flask import Flask, jsonify, request
from flask_cors import CORS
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.parse import urlparse
import socket
import ipaddress
import re

app = Flask(__name__)
CORS(app)


def check_website(website):
    if not website:
        return {
            "message": "No company website was provided.",
            "title": ""
        }

    try:
        url = website.strip()

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        parsed = urlparse(url)
        host = parsed.hostname

        if not host or parsed.scheme not in ("http", "https"):
            raise ValueError("Invalid website address")

        addresses = socket.getaddrinfo(host, None)

        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])
            if not ip.is_global:
                raise ValueError("Private website addresses are not allowed")

        class NoRedirect(HTTPRedirectHandler):
            def redirect_request(self, req, fp, code, msg, headers, newurl):
                return None

        opener = build_opener(NoRedirect())
        req = Request(url, headers={"User-Agent": "InternSureAI-Demo"})

        with opener.open(req, timeout=6) as response:
            return {
                "message": "Website responded successfully. This does not prove company legitimacy.",
                "title": response.headers.get("Content-Type", "Web page")
            }

    except Exception:
        return {
            "message": "Website could not be verified or accessed. Check the URL manually.",
            "title": ""
        }


def check_email_domain(email, website):
    if not email or not website:
        return {
            "message": "Email and website are both required for domain comparison."
        }

    try:
        email_domain = email.lower().split("@")[-1].strip()
        website_domain = urlparse(
            website if "://" in website else "https://" + website
        ).hostname.lower()

        public_emails = [
            "gmail.com", "yahoo.com", "outlook.com",
            "hotmail.com", "rediffmail.com"
        ]

        if email_domain in public_emails:
            return {
                "message": "Recruiter uses a public email provider. Verify their identity independently."
            }

        if email_domain == website_domain or email_domain.endswith("." + website_domain):
            return {
                "message": "Recruiter email domain matches the supplied website domain. This is not proof of authenticity."
            }

        return {
            "message": "Warning: Recruiter email domain does not match the supplied company website domain."
        }

    except Exception:
        return {"message": "Could not compare the email and website domains."}


def analyze_offer(details):
    text = details.lower()
    observations = []
    follow_ups = []
    score = 10

    warning_phrases = {
        "registration fee": "The offer mentions a registration fee.",
        "security deposit": "The offer mentions a security deposit.",
        "pay immediately": "The message creates payment urgency.",
        "guaranteed job": "The offer promises a guaranteed job.",
        "no interview": "The offer mentions selection without an interview.",
        "urgent": "The message uses urgency-related language.",
        "limited seats": "The message uses limited-seat pressure."
    }

    for phrase, message in warning_phrases.items():
        if phrase in text:
            observations.append(message)
            score += 12

    if not observations:
        observations.append("No listed suspicious phrases were detected.")

    follow_ups.extend([
        "Contact the company using details from its independently located official website.",
        "Verify the recruiter and job opening with the company's HR team.",
        "Never pay money to secure an internship or job."
    ])

    limitations = [
        "This is a rule-based screening demonstration, not a trained ML prediction.",
        "A matching email domain or reachable website does not prove authenticity.",
        "Human verification is required before accepting an offer."
    ]

    return observations, follow_ups, limitations, min(score, 100)


@app.get("/")
def home():
    return jsonify({
        "message": "InternSure AI backend is running.",
        "module": "Company and Offer Screening",
        "framework": "Flask with Python rule-based checks"
    })


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/analyze")
def analyze():
    data = request.get_json(silent=True) or {}

    company = str(data.get("company_name", "")).strip()
    website = str(data.get("website", "")).strip()
    email = str(data.get("recruiter_email", "")).strip()
    details = str(data.get("offer_details", "")).strip()

    if not company:
        return jsonify({"error": "Please enter the company name."}), 400

    if not website and not email and not details:
        return jsonify({
            "error": "Enter a website, recruiter email, or offer details."
        }), 400

    website_result = check_website(website)
    domain_result = check_email_domain(email, website)

    observations, followups, limitations, score = analyze_offer(details)

    if "Warning:" in domain_result["message"]:
        score += 20

    if "public email provider" in domain_result["message"]:
        score += 15

    score = min(score, 100)

    if score >= 60:
        level = "high"
    elif score >= 30:
        level = "medium"
    else:
        level = "low"

    return jsonify({
        "company_name": company,
        "risk_score": score,
        "level": level,
        "summary": "Screening completed. Review the warnings and independently verify the offer.",
        "score_note": "Illustrative rule-based score, not a probability of fraud.",
        "website_result": website_result,
        "domain_result": domain_result,
        "llm_result": {
            "observations": observations,
            "follow_up_checks": followups,
            "limitations": limitations
        }
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
