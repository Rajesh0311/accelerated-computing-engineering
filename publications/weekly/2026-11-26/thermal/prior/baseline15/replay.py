"""Replay a cooling screen with explicit evidence, actions and resource use."""
import csv
import json
import math
from collections import Counter
from pathlib import Path

FIRST, FOLLOW_UP = 220, 320
LIMIT = 0.25
SCENARIOS = {
    "normal": (2, 320, True),
    "source_unavailable": (2, 320, False),
    "attempt_budget": (1, 320, True),
    "deadline": (2, 319, True),
}


def replay(first, acquire_follow_up, *, max_attempts, deadline):
    events = []

    def event(time, action, status, residual=None, attempts=0):
        events.append({"elapsed_s": time, "action": action, "status": status,
                       "residual_K": residual, "observation_attempts": attempts,
                       "readings_delivered": int(residual is not None)})

    event(FIRST, "observe", "received", first, 1)
    if abs(first) > LIMIT:
        decision, reason = "FLAG", "first_exceeds_tolerance"
    elif max_attempts < 2 or deadline < FOLLOW_UP:
        decision = "INCOMPLETE"
        reason = ("attempt_budget_and_deadline" if max_attempts < 2 and deadline < FOLLOW_UP
                  else "attempt_budget" if max_attempts < 2 else "deadline")
        event(FIRST, "observe", "denied")
    else:
        second = acquire_follow_up()
        if second is None or not math.isfinite(second):
            event(FOLLOW_UP, "observe", "unavailable", attempts=1)
            decision, reason = "INCOMPLETE", "source_unavailable"
        else:
            event(FOLLOW_UP, "observe", "received", second, 1)
            flag = abs(second) > LIMIT
            decision, reason = ("FLAG", "second_exceeds_tolerance") if flag else ("CLEAR", "pair_within_tolerance")
    event(events[-1]["elapsed_s"], "decide", decision)
    resources = {k: sum(e[k] for e in events) for k in ("observation_attempts", "readings_delivered")}
    resources["elapsed_s"] = events[-1]["elapsed_s"]
    return {"events": events, "decision": decision, "reason": reason, "resources": resources}


def boundary_controls():
    def forbidden():
        raise AssertionError("follow-up acquired without need or permission")

    for first in (-LIMIT, LIMIT):
        assert replay(first, lambda: LIMIT, max_attempts=2, deadline=320)["decision"] == "CLEAR"
        assert replay(first, lambda: -0.251, max_attempts=2, deadline=320)["decision"] == "FLAG"
    assert replay(-0.251, forbidden, max_attempts=1, deadline=319)["decision"] == "FLAG"
    assert replay(0.0, forbidden, max_attempts=1, deadline=319)["reason"] == "attempt_budget_and_deadline"
    assert replay(0.0, lambda: float("nan"), max_attempts=2, deadline=320)["reason"] == "source_unavailable"


def evaluate(source):
    boundary_controls()
    rows = []
    times = source["times_s"]
    for case in source["cases"]:
        first = case["noisy"][times.index(FIRST)]
        second = case["noisy"][times.index(FOLLOW_UP)]
        oracle = "FLAG" if max(abs(first), abs(second)) > LIMIT else "CLEAR"
        for name, (max_attempts, deadline, available) in SCENARIOS.items():
            calls = []

            def acquire():
                calls.append(FOLLOW_UP)
                return second if available else None

            trace = replay(first, acquire, max_attempts=max_attempts, deadline=deadline)
            if abs(first) > LIMIT:
                expected, reason, costs, expected_calls = "FLAG", "first_exceeds_tolerance", (1, 1, 220), []
            elif name == "normal":
                reason = "second_exceeds_tolerance" if oracle == "FLAG" else "pair_within_tolerance"
                expected, costs, expected_calls = oracle, (2, 2, 320), [320]
            elif name == "source_unavailable":
                expected, reason, costs, expected_calls = "INCOMPLETE", name, (2, 1, 320), [320]
            else:
                expected, reason, costs, expected_calls = "INCOMPLETE", name, (1, 1, 220), []
            assert trace["decision"] == expected and trace["reason"] == reason
            assert tuple(trace["resources"][k] for k in ("observation_attempts", "readings_delivered", "elapsed_s")) == costs
            assert calls == expected_calls
            assert (trace["decision"] == "CLEAR") <= (trace["resources"]["readings_delivered"] == 2)
            rows.append({"case_id": f'{case["family"]}:{case["plant"]}:{case["seed"]}',
                         "scenario": name, "oracle": oracle, **trace})
    assert len(source["cases"]) == 128 and len({r["case_id"] for r in rows}) == 128
    return rows


def summarize(rows):
    for scenario in SCENARIOS:
        group = [row for row in rows if row["scenario"] == scenario]
        totals = Counter(r["decision"] for r in group)
        yield {"scenario": scenario, **{k: totals[k] for k in ("FLAG", "CLEAR", "INCOMPLETE")},
               "unresolved_oracle_flags": sum(r["oracle"] == "FLAG" and r["decision"] == "INCOMPLETE" for r in group),
               **{k: sum(r["resources"][k] for r in group) for k in ("observation_attempts", "readings_delivered", "elapsed_s")}}


if __name__ == "__main__":
    import sys
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    cases = evaluate(json.loads(Path("thermal_source.json").read_text()))
    summary = list(summarize(cases))
    (out / "traces.json").write_text(json.dumps(cases, allow_nan=False, indent=2) + "\n")
    with (out / "summary.csv").open("w", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=list(summary[0]))
        writer.writeheader()
        writer.writerows(summary)
    print(json.dumps({"validated_traces": len(cases), "boundary_assertions": 7, "summary": summary}, indent=2))
