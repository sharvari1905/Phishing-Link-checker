from urllib.parse import urlparse
import ipaddress


def extract_features(url):
    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    features = {
        "url_length": len(url),
        "hostname_length": len(hostname),
        "dot_count": url.count("."),
        "hyphen_count": url.count("-"),
        "at_count": url.count("@"),
        "question_count": url.count("?"),
        "equal_count": url.count("="),
        "digit_count": sum(c.isdigit() for c in url),
        "has_https": int(parsed.scheme == "https"),
        "has_ip": has_ip,
        "path_depth": parsed.path.count("/"),
        "has_suspicious_keyword": int(
            any(word in url.lower() for word in
                ["login", "verify", "password", "account", "bank"])
        )
    }

    return features