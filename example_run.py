import asyncio
import json
from pathlib import Path
from training_data_bot import TrainingDataBot

def convert_jsonl_to_json(jsonl_path, json_path):
    """Convert JSONL file to JSON file."""
    lines = []
    with open(jsonl_path, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                lines.append(json.loads(line))
    Path(json_path).write_text(json.dumps(lines, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f"✅ Converted {jsonl_path} → {json_path}")

async def main():
    bot = TrainingDataBot()

    # Folder containing your input files
    input_folder = Path("sample_docs")

    # Get all supported files recursively
    all_files = [
        str(f)
        for f in input_folder.rglob("*")
        if f.is_file() and f.suffix.lower() in {".txt", ".md", ".pdf", ".docx", ".html", ".json", ".csv"}
    ]

    if not all_files:
        print("⚠️ No supported files found in sample_docs/. Add some .txt, .pdf, .docx, etc.")
        return

    print(f"📂 Found {len(all_files)} file(s):")
    for f in all_files:
        print(" -", f)

    # Load and process all found files
    docs = await bot.load_documents(all_files)
    dataset = await bot.process_documents(documents=docs)

    # Export dataset
    output_path = Path("output/my_training_data.jsonl")
    output_path.parent.mkdir(exist_ok=True)
    await bot.export_dataset(dataset, output_path)
    print(f"\n✅ Exported dataset with {dataset.total_examples} examples to: {output_path}")
    
    # Convert JSONL to JSON
    json_output_path = Path("output/my_training_data.json")
    convert_jsonl_to_json(output_path, json_output_path)

if __name__ == "__main__":
    asyncio.run(main())
