"""Validate ACE planning consistency; this does not certify learning or gate passes."""
from pathlib import Path
from datetime import date, datetime, timedelta
import argparse
import calendar
import json
import re
import subprocess
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def check(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def window(allocations):
    keys = sorted(allocations)
    first, last = (datetime.strptime(k, "%Y-%m") for k in (keys[0], keys[-1]))
    if first == last:
        return first.strftime("%b %Y")
    if first.year == last.year:
        return first.strftime("%b") + "–" + last.strftime("%b %Y")
    return first.strftime("%b %Y") + "–" + last.strftime("%b %Y")


def rows(text, pattern):
    return [[cell.strip() for cell in line.split("|")[1:-1]]
            for line in text.splitlines() if re.match(pattern, line)]


def block(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", help="Optional Git ref to check unchanged evidence/method against")
    args = parser.parse_args()
    plan = json.loads(read("00-programme/ACE_SCHEDULE.json"))
    atlas = read("00-programme/ACE_ATLAS.md")
    progress = read("00-programme/ACE_PROGRESS.md")
    packages = plan["core"] + plan["platform"]
    by_id = {p["id"]: p for p in packages}
    check(len(by_id) == len(packages), "duplicate package ID")
    check(len(plan["core"]) == 29 and len(plan["platform"]) == 8, "unexpected package count")
    months = [m["month"] for m in plan["months"]]
    start, finish = date.fromisoformat(plan["core_start"]), date.fromisoformat(plan["target_completion"])
    expected_months = []
    current = start.replace(day=1)
    while current <= finish:
        expected_months.append(current.strftime("%Y-%m"))
        current = (current.replace(day=28) + timedelta(days=4)).replace(day=1)
    check(months == expected_months, "monthly plan is not contiguous or does not cover core")
    check(date.fromisoformat(plan["foundation_end"]) < start, "foundation/core boundary")

    for package in packages:
        allocations = package["allocations"]
        check(allocations and set(allocations) <= set(months), f"allocation outside core: {package['id']}")
        check(all(isinstance(h, (int, float)) and h > 0 for h in allocations.values()), "invalid hours")
        check(sum(allocations.values()) == package["hours"], f"hour mismatch: {package['id']}")
        check(set(package["gates"]) <= set(range(1, 17)), f"invalid gate: {package['id']}")
        for dependency in package.get("prerequisites", []):
            check(dependency in by_id, f"unknown prerequisite {dependency}")
            check(max(by_id[dependency]["allocations"]) <= min(allocations),
                  f"prerequisite ends after dependent begins: {dependency} -> {package['id']}")
    # Explicitly detect cycles, including same-month dependencies.
    visited, visiting = set(), set()
    def visit(key):
        check(key not in visiting, f"dependency cycle at {key}")
        if key in visited:
            return
        visiting.add(key)
        for dep in by_id[key].get("prerequisites", []):
            visit(dep)
        visiting.remove(key)
        visited.add(key)
    for key in by_id:
        visit(key)

    for kind, budget in (("core", "core_budget_hours"), ("platform", "platform_budget_hours")):
        check(sum(p["hours"] for p in plan[kind]) == plan[budget], f"{kind} budget mismatch")
    for month in plan["months"]:
        key = month["month"]
        y, m = map(int, key.split("-"))
        days = calendar.monthrange(y, m)[1]
        for kind in ("core", "platform"):
            hours = sum(p["allocations"].get(key, 0) for p in plan[kind])
            check(hours == month[kind + "_hours"], f"monthly {kind} sum mismatch: {key}")
        check(month["core_hours"] <= days / 7 * plan["core_hours_per_week"], f"core overload: {key}")
        check(month["platform_hours"] <= days / 7 * max(plan["platform_hours_per_week"]), f"platform overload: {key}")
        check(month["core_hours"] + month["platform_hours"] <= days / 7 * 20, f"total overload: {key}")
    days = (finish - start).days + 1
    total = plan["core_budget_hours"] + plan["platform_budget_hours"]
    reserve = days / 7 * 19 - total
    check(reserve >= 0, "plan exceeds lower total capacity")

    a_rows = rows(atlas, r"^\| C\d{2} \|")
    p_rows = rows(progress, r"^\| C\d{2} \|")
    check(len(a_rows) == len(p_rows) == len(plan["core"]), "missing/extra core board rows")
    for package, a, p in zip(plan["core"], a_rows, p_rows):
        check(a[0] == p[0] == package["id"], "core ID/order mismatch")
        check(a[2] == p[1] == package["name"], f"resource-name drift: {package['id']}")
        check(int(a[3]) == int(p[2]) == package["hours"], f"board-hour drift: {package['id']}")
        check(a[4] == p[4] == window(package["allocations"]), f"board-window drift: {package['id']}")
        check(a[5] == (", ".join(package["prerequisites"]) or "Foundation admission"), f"prerequisite drift: {package['id']}")
        check(a[7] == p[6] == package["status"], f"status drift: {package['id']}")

    for text in (atlas, progress):
        cp_rows = rows(text, r"^\| CP\d \|")
        check(len(cp_rows) == 8, "platform row count")
        for package, row in zip(plan["platform"], cp_rows):
            check(row[0] == package["id"] and int(row[2]) == package["hours"] and row[3] == window(package["allocations"]), "platform board drift")
    for path in ("ACE_ATLAS.md", "ACE_LOCKED_BASELINE.md", "ACE_ROADMAP.md", "ACE_PROGRESS.md"):
        text = read("00-programme/" + path)
        table = rows(text, r"^\| 202[67]-\d{2} \|")
        check(len(table) == len(months), f"monthly row count: {path}")
        for row, month in zip(table, plan["months"]):
            check(row == [month["month"], str(month["core_hours"]), str(month["platform_hours"]), month["core_focus"], month["platform_focus"], month["milestone"]], f"monthly table drift: {path}")
        check("1 December 2026" in text and "31 October 2027" in text, f"date header drift: {path}")
    for path in ("ACE_ATLAS.md", "ACE_ROADMAP.md", "ACE_PROGRESS.md"):
        table = rows(read("00-programme/" + path), r"^\| FV\d \|")
        check(table == [[p["id"], p["name"], p["hours"], p["window"], p["status"]] for p in plan["credential_continuation"]], f"credential drift: {path}")

    roadmap = read("00-programme/ACE_ROADMAP.md")
    for phase in range(1, 13):
        expected = sum(p["hours"] for p in plan["core"] if p["phase"] == phase)
        match = re.search(rf"# Phase {phase} —.*?\*\*Expected effort:\*\* (\d+)", roadmap, re.S)
        check(match and int(match.group(1)) == expected, f"roadmap phase effort drift: P{phase}")
    gates = rows(block(atlas, "# 16 Evidence Gates", "# Target Competency Levels"), r"^\| \*\*\d+\*\* \|")
    check([int(r[0].strip("*")) for r in gates] == list(range(1, 17)), "gate identities/count changed")
    check(gates[0][3] == "**PASSED**", "historical Gate 1 result changed")

    weekly = rows(read("00-programme/ACE_WEEKLY_EVIDENCE_CALENDAR.md"), r"^\| \d+ \|")
    check(len(weekly) == len(plan["weekly_reporting_plan"]) == 56, "weekly count mismatch")
    prior_end = None
    for row, item in zip(weekly, plan["weekly_reporting_plan"]):
        check(row == [str(item["week"]), item["window"], item["focus"], item["artifact"], item["angle"], item["visual"]], "weekly JSON/Markdown drift")
        left, right = map(date.fromisoformat, item["window"].split("–"))
        check(left <= right, "invalid weekly interval")
        if prior_end:
            check(left == prior_end + timedelta(days=1), "gap/overlap in reporting weeks")
        prior_end = right
    check(prior_end == finish, "reporting calendar does not end at completion target")

    evolution = plan["hardware_evolution"]
    coverage = evolution["coverage"]
    check([item["id"] for item in coverage] == [f"H{i:02}" for i in range(1, 9)],
          "hardware-evolution coverage missing or duplicated")
    embedded = {}
    spec = read(evolution["specification"])
    tracking = rows(progress, r"^\| H\d{2} \|")
    check(len(tracking) == len(coverage), "hardware-evolution tracker count")
    for item, row in zip(coverage, tracking):
        check(item["output"] and item["depth"] and item["id"] in spec,
              f"hardware-evolution scope missing: {item['id']}")
        allocations = item["embedded_allocations"]
        display = "; ".join(f"{a['package']} {a['month']}: {a['hours']} h" for a in allocations)
        check(row[:4] == [item["id"], item["skill"], display, item["status"]],
              f"hardware-evolution tracker drift: {item['id']}")
        for allocation in allocations:
            owner, month, hours = (allocation[k] for k in ("package", "month", "hours"))
            check(owner in by_id and month in by_id[owner]["allocations"],
                  f"hardware-evolution owner/window invalid: {item['id']}")
            check(isinstance(hours, (int, float)) and hours > 0, "invalid embedded hours")
            embedded[owner, month] = embedded.get((owner, month), 0) + hours
    for (owner, month), hours in embedded.items():
        check(hours <= by_id[owner]["allocations"][month],
              f"hardware-evolution selections overbook {owner} in {month}")
    check(sum(embedded.values()) == 32, "hardware-evolution embedded budget drift")
    continuation = evolution["continuation"]
    check(continuation["review_months"] == ["2028-03", "2028-06", "2028-09", "2028-12"]
          and continuation["hours_per_review"] == 2, "continuation review allocation drift")
    print("PASS: H01–H08 coverage and tracker agree; 32 embedded hours fit existing package/month budgets.")

    paths = [ROOT / "README.md", ROOT / "01-computer-architecture/CURRENT_SPRINT.md"]
    paths += list((ROOT / "00-programme").rglob("*.md"))
    for path in paths:
        text = path.read_text(encoding="utf-8-sig")
        check(sum(line.startswith("```") for line in text.splitlines()) % 2 == 0, f"unclosed code fence: {path.name}")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if re.match(r"[a-zA-Z]+:", target) or target.startswith("#"):
                continue
            local = unquote(target.split("#", 1)[0])
            check((path.parent / local).exists(), f"broken local link: {path.name} -> {target}")

    if args.baseline:
        def old(path):
            return subprocess.check_output(["git", "show", f"{args.baseline}:{path}"], cwd=ROOT).decode("utf-8-sig")
        tracked = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", args.baseline], cwd=ROOT).decode().splitlines()
        protected = [p for p in tracked if p.startswith(("01-computer-architecture/evidence-gate-01-memory-locality/", "publications/")) or p == "00-programme/TODAY.md"]
        for path in protected:
            expected = subprocess.check_output(["git", "show", f"{args.baseline}:{path}"], cwd=ROOT)
            actual = (ROOT / path).read_bytes()
            check(actual.replace(b"\r\n", b"\n") == expected.replace(b"\r\n", b"\n"), f"historical/frozen file changed: {path}")
        check(block(old("00-programme/ACE_ATLAS.md"), "# 16 Evidence Gates", "# Target Competency Levels") == block(atlas, "# 16 Evidence Gates", "# Target Competency Levels"), "gate definitions/results changed")
        sci_path = "00-programme/ACE_SCIENTIFIC_PROGRAMME.md"
        for start_heading, end_heading in (("## 5. Experiment coverage registry", "## 6. Correctness admission"), ("## 6. Correctness admission", "## 8.")):
            check(block(old(sci_path), start_heading, end_heading) == block(read(sci_path), start_heading, end_heading), "scientific protocol/admissibility changed")
        old_rows = rows(old("00-programme/ACE_WEEKLY_EVIDENCE_CALENDAR.md"), r"^\| \d+ \|")
        check(weekly[:5] == old_rows[:5], "historical reporting-plan rows changed")
        print(f"PASS: historical artefacts, frozen pointers, 16 gates and scientific admission/protocols match {args.baseline}.")
    print(f"PASS: 29 core packages + 8 platform modules = {total} hours; all monthly capacity checks pass.")
    print(f"PASS: dependencies, Atlas/tracker/roadmap, 56 reporting windows, credential dates and local links agree.")
    print(f"Reserve at 19 hours/week: {reserve:.1f} hours. Readiness and hardware evidence still govern actual completion.")


if __name__ == "__main__":
    main()
