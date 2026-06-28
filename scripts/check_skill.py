from pathlib import Path

text = Path(__file__).resolve().parents[1].joinpath("SKILL.md").read_text()
required = [
    "name: career-knowledge-base-builder",
    "First Invocation",
    "Project Card Questions",
    "Website Workflow",
    "React Bits",
    "Portfolio And Redaction",
]

missing = [item for item in required if item not in text]
assert not missing, f"Missing required sections: {missing}"
print("career-knowledge-base-builder skill ok")
