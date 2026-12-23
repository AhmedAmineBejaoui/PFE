import hashlib
import hmac
import unittest

from app.utils import verify_webhook_signature


class WebhookSignatureTests(unittest.TestCase):
    def setUp(self):
        self.body = b'{"fixture":"synthetic"}'
        self.secret = "fixture-only-secret"
        self.signature = "sha256=" + hmac.new(
            self.secret.encode(), self.body, hashlib.sha256
        ).hexdigest()

    def test_github_requires_sha256_of_exact_raw_bytes(self):
        headers = {"x-hub-signature-256": self.signature}
        self.assertTrue(verify_webhook_signature(self.body, headers, "github", self.secret))
        self.assertFalse(verify_webhook_signature(self.body + b" ", headers, "github", self.secret))
        self.assertFalse(verify_webhook_signature(self.body, headers, "github", "other-fixture"))

    def test_github_rejects_legacy_absent_and_malformed_signatures(self):
        legacy = "sha1=" + hmac.new(self.secret.encode(), self.body, hashlib.sha1).hexdigest()
        for headers in [
            {},
            {"x-hub-signature": legacy},
            {"x-hub-signature-256": legacy},
            {"x-hub-signature-256": "sha256=not-hex"},
            {"x-hub-signature-256": "sha256=é"},
        ]:
            self.assertFalse(verify_webhook_signature(self.body, headers, "github", self.secret))

    def test_unknown_provider_and_empty_secret_fail_closed(self):
        headers = {"x-hub-signature-256": self.signature}
        self.assertFalse(verify_webhook_signature(self.body, headers, "other", self.secret))
        self.assertFalse(verify_webhook_signature(self.body, headers, "", self.secret))
        self.assertFalse(verify_webhook_signature(self.body, headers, "github", " "))

    def test_gitlab_uses_configured_token_only(self):
        self.assertTrue(verify_webhook_signature(
            self.body, {"x-gitlab-token": self.secret}, "gitlab", self.secret
        ))
        for headers in [{}, {"x-gitlab-token": "incorrect"}, {"x-gitlab-token": "é"}]:
            self.assertFalse(verify_webhook_signature(self.body, headers, "gitlab", self.secret))
