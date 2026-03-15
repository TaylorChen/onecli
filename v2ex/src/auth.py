import json
from pathlib import Path
from typing import Dict, Optional
from .api import V2exAPI

CONFIG_DIR = Path.home() / ".config" / "onecli" / "v2ex"
CONFIG_FILE = CONFIG_DIR / "config.json"

class V2exAuth:
    def __init__(self):
        self.config_dir = CONFIG_DIR
        self.config_file = CONFIG_FILE
        self._ensure_config_dir()

    def _ensure_config_dir(self):
        self.config_dir.mkdir(parents=True, exist_ok=True)

    def save_config(self, token: str = None, cookies: Dict = None):
        config = self.load_config() or {}
        if token: config["token"] = token
        if cookies: config["cookies"] = cookies
        with open(self.config_file, "w") as f:
            json.dump(config, f)

    def load_config(self) -> Optional[Dict]:
        if not self.config_file.exists():
            return None
        with open(self.config_file, "r") as f:
            return json.load(f)

    def get_api_client(self) -> V2exAPI:
        config = self.load_config()
        if config:
            return V2exAPI(token=config.get("token"), cookies=config.get("cookies"))
        return V2exAPI()
