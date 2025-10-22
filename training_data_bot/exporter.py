import json
from pathlib import Path
from .models import Dataset

def export_dataset_jsonl(dataset: Dataset, output_path):
    p = Path(output_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        for ex in dataset.examples:
            f.write(json.dumps(ex, ensure_ascii=False) + '\n')
    return p
