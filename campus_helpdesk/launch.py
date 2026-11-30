"""Run the public Streamlit UI and loopback-only FastAPI on one service."""

import os
import signal
import subprocess
import sys
import time
from pathlib import Path


def main() -> None:
    def shutdown(signum, _frame):
        raise SystemExit(128 + signum)

    signal.signal(signal.SIGTERM, shutdown)
    signal.signal(signal.SIGINT, shutdown)
    root = Path(__file__).resolve().parent
    port = os.getenv("PORT", "8501")
    api_port = os.getenv("CAMPUS_API_PORT", "8000")
    children = []
    try:
        children.append(subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "api:app", "--host", "127.0.0.1", "--port", api_port],
            cwd=root,
        ))
        children.append(subprocess.Popen(
            [sys.executable, "-m", "streamlit", "run", "ui.py", "--server.address", "0.0.0.0",
             "--server.port", port, "--server.headless", "true"],
            cwd=root,
            env={**os.environ, "CAMPUS_API_URL": f"http://127.0.0.1:{api_port}"},
        ))
        while all(child.poll() is None for child in children):
            time.sleep(0.25)
        raise SystemExit(1)
    finally:
        for child in children:
            if child.poll() is None:
                child.terminate()
        for child in children:
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()


if __name__ == "__main__":
    main()
