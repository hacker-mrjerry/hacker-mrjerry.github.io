import json
import pathlib

root = pathlib.Path(__file__).parent
qpath = root / "questions.json"
questions = json.loads(qpath.read_text(encoding="utf-8")) if qpath.exists() else {}

items = []
for f in sorted((root / "programs").rglob("*.py")):
    rel = f.relative_to(root).as_posix()
    info = questions.get(rel, {})
    items.append({
        "file": rel,
        "label": info.get("label", ""),
        "question": info.get("question") or f.stem.replace("_", " "),
        "code": f.read_text(encoding="utf-8"),
    })

(root / "programs.json").write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(items), "programs indexed into programs.json")
