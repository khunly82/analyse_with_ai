import json
import logging
import time
from datetime import UTC, datetime
from pathlib import Path

from fastapi import FastAPI, Request

from app.config import LOG_FILE


def install_request_logging(app: FastAPI) -> None:
    """Écrit une ligne JSON par requête dans le fichier de logs de développement."""
    Path(LOG_FILE).parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("shop.requests")
    logger.setLevel(logging.INFO)
    logger.propagate = False
    handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(handler)

    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        started = time.perf_counter()
        response = await call_next(request)
        logger.info(
            json.dumps(
                {
                    "ts": datetime.now(UTC).isoformat(),
                    "method": request.method,
                    "path": request.url.path,
                    "query": request.url.query,
                    "status": response.status_code,
                    "duration_ms": round((time.perf_counter() - started) * 1000, 1),
                }
            )
        )
        return response
