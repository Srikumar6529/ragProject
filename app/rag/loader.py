from pathlib import Path
from typing import List, Dict


def load_txt_documents(folder_path: str) -> List[Dict[str, str]]:
    docs = []
    folder = Path(folder_path)

    for file_path in folder.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")
        docs.append({
            "source": file_path.name,
            "text": text
        })

    return docs