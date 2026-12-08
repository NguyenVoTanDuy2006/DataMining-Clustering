"""Generate an offline dependency viewer from the project's Markdown checklist."""

import argparse
from graphlib import CycleError, TopologicalSorter
import json
from pathlib import Path
import re


def read_tasks(path):
    """Read task rows and validate every dependency before exporting."""
    tasks = {}
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not re.match(r"^\s*\|\s*\[[ xX]\]\s*\|", line):
            continue
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        if len(cells) != 8 or not re.fullmatch(r"\d{2}-\d{2}", cells[1]):
            raise ValueError(f"Dòng {line_number}: hàng task không đúng định dạng")
        tick, task_id, kind, owner, deadline, dependencies, effort, description = cells
        if task_id in tasks:
            raise ValueError(f"Dòng {line_number}: trùng mã task {task_id}")
        parents = [] if dependencies in {"", "—", "-"} else re.split(r"\s*,\s*", dependencies)
        status = "Done" if tick.lower() == "[x]" else "Open"
        if status == "Open":
            status = next(
                (label for label in ("Blocked", "Partial") if f"**{label}:" in description),
                "Open",
            )
        tasks[task_id] = dict(id=task_id, kind=kind, owner=owner, deadline=deadline,
                              parents=parents, effort=effort, description=description,
                              status=status, line=line_number)
    if not tasks:
        raise ValueError("Checklist không có hàng task")
    for task in tasks.values():
        for parent in task["parents"]:
            if parent not in tasks:
                raise ValueError(f'{task["id"]}: dependency không tồn tại: {parent}')
    list(TopologicalSorter({key: task["parents"] for key, task in tasks.items()}).static_order())
    return list(tasks.values())


def main():
    """Write a self-contained HTML snapshot with embedded checklist data."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checklist", type=Path, default=Path("docs/checklist.md"))
    parser.add_argument("--output", type=Path, default=Path("docs/task-graph.html"))
    args = parser.parse_args()
    try:
        tasks = read_tasks(args.checklist)
    except (OSError, ValueError, CycleError) as exc:
        parser.exit(1, f"{exc}\n")
    payload = json.dumps(
        {"source": str(args.checklist), "tasks": tasks}, ensure_ascii=False
    ).replace("<", "\\u003c")
    template = Path(__file__).with_name("checklist_graph.html")
    args.output.write_text(
        template.read_text(encoding="utf-8").replace("__CHECKLIST_DATA__", payload),
        encoding="utf-8",
    )
    print(f"{args.output}: {len(tasks)} tasks, {sum(len(t['parents']) for t in tasks)} dependencies")


if __name__ == "__main__":
    main()
