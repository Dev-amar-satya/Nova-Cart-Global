import json
import pandas as pd
from pathlib import Path
from typing import List, Dict, Any

class DocumentLoader:
    def load(self, file_path: Path) -> List[Dict[str, Any]]:
        suffix = file_path.suffix.lower()
        if suffix == ".json":
            return self._load_json(file_path)
        elif suffix == ".csv":
            return self._load_csv(file_path)
        elif suffix in [".txt", ".md"]:
            return self._load_text(file_path)
        else:
            raise ValueError(f"Unsupported file type: {suffix}")

    def _load_json(self, file_path: Path) -> List[Dict[str, Any]]:
        with open(file_path, 'r') as f:
            data = json.load(f)
        if isinstance(data, list):
            return [{"content": json.dumps(item), "metadata": {"source": file_path.name}} for item in data]
        return [{"content": json.dumps(data), "metadata": {"source": file_path.name}}]

    def _load_csv(self, file_path: Path) -> List[Dict[str, Any]]:
        df = pd.read_csv(file_path)
        return [{"content": row.to_json(), "metadata": {"source": file_path.name}} for _, row in df.iterrows()]

    def _load_text(self, file_path: Path) -> List[Dict[str, Any]]:
        with open(file_path, 'r') as f:
            content = f.read()
        return [{"content": content, "metadata": {"source": file_path.name}}]

loader = DocumentLoader()
