import json
from pathlib import Path
from typing import Dict, Optional
from .api import ZhihuAPI

CONFIG_DIR = Path.home() / ".config" / "onecli" / "zhihu"
CONFIG_FILE = CONFIG_DIR / "config.json"

class ZhihuAuth:
    def __init__(self):
        self.config_dir = CONFIG_DIR
        self.config_file = CONFIG_FILE
        self._ensure_config_dir()

    def _ensure_config_dir(self):
        self.config_dir.mkdir(parents=True, exist_ok=True)

    def save_config(self, cookies: Dict = None):
        config = self.load_config() or {}
        if cookies: config["cookies"] = cookies
        with open(self.config_file, "w") as f:
            json.dump(config, f)

    def load_config(self) -> Optional[Dict]:
        if not self.config_file.exists():
            return None
        with open(self.config_file, "r") as f:
            return json.load(f)

    def get_api_client(self) -> ZhihuAPI:
        config = self.load_config()
        if config and config.get("cookies"):
            return ZhihuAPI(cookies=config.get("cookies"))
        return ZhihuAPI()

    def save_last_feed(self, data: Dict):
        """保存最近一次获取的 Feed 流数据"""
        cache_file = self.config_dir / "last_feed.json"
        with open(cache_file, "w") as f:
            json.dump(data, f)

    def load_last_feed(self) -> Optional[Dict]:
        """读取最近一次获取的 Feed 流数据"""
        cache_file = self.config_dir / "last_feed.json"
        if not cache_file.exists():
            return None
        with open(cache_file, "r") as f:
            return json.load(f)
