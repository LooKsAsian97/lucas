"""Start the notebook and open its local page."""
import http.client
import json
from pathlib import Path
import subprocess
import sys
import time
import webbrowser

ROOT = Path(__file__).resolve().parent


def ready():
    connection = http.client.HTTPConnection("127.0.0.1", 8768, timeout=2)
    try:
        connection.request("GET", "/health")
        response = connection.getresponse()
        return response.status == 200 and json.loads(response.read()).get("app") == "nova-local-lab-notebook"
    except (OSError, ValueError, http.client.HTTPException):
        return False
    finally:
        connection.close()


if __name__ == "__main__":
    if not ready():
        python = Path(sys.executable).with_name("pythonw.exe")
        if not python.exists():
            python = Path(sys.executable)
        subprocess.Popen([str(python), "-B", str(ROOT / "notebook.py")], cwd=ROOT,
                         creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    for _ in range(30):
        if ready():
            webbrowser.open("http://127.0.0.1:8768/")
            break
        time.sleep(0.5)
