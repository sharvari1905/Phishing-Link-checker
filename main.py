from urllib.parse import urlparse
import re

def check_url(url):
    score = 0
    reasons = []

    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    # Check URL length
    if len(url) > 75:
        score += 1
        reasons.append("Unusually long URL")

    # Check suspicious keywords
    keywords = ["login", "verify", "password", "account", "bank"]

    for word in keywords:
        if word in url.lower():
            score += 1
            reasons.append(f"Suspicious keyword: {word}")

    # Check IP address as hostname
    if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", hostname):
        score += 2
        reasons.append("URL uses an IP address instead of a domain")

    # Final verdict
    verdict = "Suspicious" if score >= 2 else "Likely Safe"

    return {
        "url": url,
        "verdict": verdict,
        "score": score,
        "reasons": reasons
    }


if __name__ == "__main__":
    test_url = "http://192.0.2.1/login/verify"
    print(check_url(test_url))