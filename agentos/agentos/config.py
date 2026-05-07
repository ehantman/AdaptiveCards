import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    db_path: str = os.environ.get("AGENTOS_DB", "agentos.db")
    http_host: str = os.environ.get("AGENTOS_HOST", "127.0.0.1")
    http_port: int = int(os.environ.get("AGENTOS_PORT", "8080"))
    max_workflow_workers: int = int(os.environ.get("AGENTOS_WORKERS", "4"))
