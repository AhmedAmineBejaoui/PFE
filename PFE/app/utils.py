import hmac
import hashlib
from typing import Dict


def verify_webhook_signature(
    raw_body: bytes,
    headers: Dict[str, str],
    provider: str,
    secret: str,
) -> bool:
    provider = (provider or "github").lower()

    if provider == "gitlab":
        token = headers.get("x-gitlab-token", "")
        return hmac.compare_digest(token, secret)

    signature_header = headers.get("x-hub-signature-256") or headers.get("x-hub-signature")
    if not signature_header:
        return False

    if signature_header.startswith("sha256="):
        signature = signature_header.split("=", 1)[1]
        digest = hmac.new(secret.encode("utf-8"), raw_body, hashlib.sha256).hexdigest()
        return hmac.compare_digest(signature, digest)

    if signature_header.startswith("sha1="):
        signature = signature_header.split("=", 1)[1]
        digest = hmac.new(secret.encode("utf-8"), raw_body, hashlib.sha1).hexdigest()
        return hmac.compare_digest(signature, digest)

    return False
