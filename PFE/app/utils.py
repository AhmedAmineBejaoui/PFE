import hashlib
import hmac
import re
from typing import Dict


def verify_webhook_signature(
    raw_body: bytes,
    headers: Dict[str, str],
    provider: str,
    secret: str,
) -> bool:
    if not isinstance(secret, str) or not secret.strip():
        return False

    provider = (provider or "").lower()
    if provider == "gitlab":
        token = headers.get("x-gitlab-token", "")
        return bool(token) and hmac.compare_digest(token.encode("utf-8"), secret.encode("utf-8"))

    if provider != "github":
        return False

    # GitHub's legacy SHA-1 signature and unknown algorithms are not accepted.
    signature = headers.get("x-hub-signature-256", "")
    if not re.fullmatch(r"sha256=[0-9a-f]{64}", signature):
        return False

    digest = hmac.new(secret.encode("utf-8"), raw_body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(signature, "sha256=" + digest)
