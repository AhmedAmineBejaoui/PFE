import os


class Settings:
    def __init__(self) -> None:
        self.app_name = os.getenv("APP_NAME", "diff-import-service")
        self.db_url = os.getenv("DB_URL", "sqlite+pysqlite:///./app.db")
        self.max_diff_bytes = int(os.getenv("MAX_DIFF_BYTES", "1048576"))
        self.max_diff_lines = int(os.getenv("MAX_DIFF_LINES", "20000"))
        self.allow_binary = os.getenv("ALLOW_BINARY", "false").lower() == "true"
        self.simulate_worker = os.getenv("SIMULATE_WORKER", "false").lower() == "true"
        self.webhook_secret = os.getenv("WEBHOOK_SECRET")
        self.webhook_provider = os.getenv("WEBHOOK_PROVIDER", "github")
        self.store_diff = os.getenv("STORE_DIFF", "false").lower() == "true"


settings = Settings()
