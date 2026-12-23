import json
import os
import sys
import threading
import webview


def get_resource_path(relative_path: str) -> str:
    """Resolve resource path both in development and inside PyInstaller bundle."""
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


def get_data_file() -> str:
    """Return persistent JSON file path in %APPDATA%\\MecanografiaFacil."""
    appdata = os.environ.get("APPDATA") or os.path.expanduser("~")
    folder = os.path.join(appdata, "MecanografiaFacil")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "progreso.json")


class Api:
    def __init__(self):
        self._lock = threading.Lock()

    def load_progress(self):
        with self._lock:
            path = get_data_file()
            if not os.path.exists(path):
                return None
            try:
                with open(path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return None

    def save_progress(self, data):
        with self._lock:
            path = get_data_file()
            tmp_path = path + ".tmp"
            try:
                with open(tmp_path, "w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                os.replace(tmp_path, path)
                return True
            except Exception:
                return False

    def reset_progress(self):
        with self._lock:
            path = get_data_file()
            try:
                if os.path.exists(path):
                    os.remove(path)
                return True
            except Exception:
                return False


def main():
    ui_path = get_resource_path(os.path.join("ui", "index.html"))
    api = Api()
    webview.create_window(
        title="TeclaFlow — Aprende sin mirar",
        url=ui_path,
        js_api=api,
        width=1120,
        height=760,
        min_size=(860, 620),
        background_color="#090d1a",
    )
    webview.start(debug=False)


if __name__ == "__main__":
    main()
