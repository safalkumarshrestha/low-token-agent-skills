import pathlib
import re
from dataclasses import dataclass


@dataclass
class SkillEntry:
    name: str
    path: str
    triggers: list[str]
    not_for: list[str]
    summary: str


def parse_index_yaml(index_path: pathlib.Path) -> list[SkillEntry]:
    '''Minimal zero-dependency parser for skills/_index.yaml.'''
    entries: list[SkillEntry] = []
    current: dict | None = None

    for raw in index_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line == "skills:":
            continue
        if line.startswith("- name:"):
            if current:
                entries.append(_to_entry(current))
            current = {"name": line.split(":", 1)[1].strip(), "triggers": [], "not_for": []}
        elif current is not None and ":" in line:
            key, val = line.split(":", 1)
            key, val = key.strip(), val.strip()
            if val.startswith("[") and val.endswith("]"):
                items = [x.strip().strip("'\"") for x in val[1:-1].split(",") if x.strip()]
                current[key] = items
            else:
                current[key] = val.strip("'\"")

    if current:
        entries.append(_to_entry(current))
    return entries


def _to_entry(data: dict) -> SkillEntry:
    return SkillEntry(
        name=data.get("name", ""),
        path=data.get("path", ""),
        triggers=data.get("triggers", []),
        not_for=data.get("not_for", []),
        summary=data.get("summary", ""),
    )


def match_skill(task: str, entries: list[SkillEntry]) -> SkillEntry | None:
    '''Selects at most one skill matching the task with highest trigger overlap.'''
    task_l = task.lower()
    best_score = 0
    best_entry = None

    for entry in entries:
        if any(nf.lower() in task_l for nf in entry.not_for if nf):
            continue
        score = sum(2 for t in entry.triggers if t.lower() in task_l)
        if entry.name.lower() in task_l:
            score += 2
        tokens = set(re.findall(r"[a-z0-9]+", task_l))
        trigger_tokens = {w for t in entry.triggers for w in re.findall(r"[a-z0-9]+", t.lower())}
        score += len(tokens & trigger_tokens)
        if score > best_score:
            best_score = score
            best_entry = entry

    return best_entry if best_score >= 2 else None
