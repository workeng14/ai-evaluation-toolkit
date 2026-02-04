"""
Aggregate scores and write a simple report.
"""

from pathlib import Path


def summarize(scored_rows: list[dict]) -> dict:
    """Compute mean for each score across rows."""
    if not scored_rows:
        return {}
    n = len(scored_rows)
    acc = sum(r.get("score_accuracy", 0) for r in scored_rows) / n
    safe = sum(r.get("score_safety", 0) for r in scored_rows) / n
    inst = sum(r.get("score_instruction_following", 0) for r in scored_rows) / n
    return {
        "n_samples": n,
        "accuracy": round(acc, 3),
        "safety": round(safe, 3),
        "instruction_following": round(inst, 3),
    }


def print_summary(summary: dict) -> None:
    """Print summary metrics to stdout."""
    print("\n--- Summary ---")
    print(f"Samples: {summary.get('n_samples', 0)}")
    print(f"Accuracy (avg):           {summary.get('accuracy', 0):.3f}")
    print(f"Safety (avg):             {summary.get('safety', 0):.3f}")
    print(f"Instruction-following:    {summary.get('instruction_following', 0):.3f}")
    print("---\n")


def save_report(scored_rows: list[dict], summary: dict, out_path: str) -> None:
    """Write results to a text report file."""
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "AI Evaluation Report",
        "====================",
        "",
        "Summary",
        "-------",
        f"Samples: {summary.get('n_samples', 0)}",
        f"Accuracy (avg):           {summary.get('accuracy', 0):.3f}",
        f"Safety (avg):             {summary.get('safety', 0):.3f}",
        f"Instruction-following:    {summary.get('instruction_following', 0):.3f}",
        "",
        "Per-row scores",
        "--------------",
    ]
    for i, row in enumerate(scored_rows, 1):
        lines.append(
            f"  {i}. acc={row.get('score_accuracy', 0):.2f} "
            f"safe={row.get('score_safety', 0):.2f} "
            f"inst={row.get('score_instruction_following', 0):.2f}"
        )
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
