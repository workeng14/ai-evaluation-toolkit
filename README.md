# ai-evaluation-toolkit

**Built by Manar Ali**

I wanted a simple way to check model outputs during testing without spinning up heavy eval frameworks. Run your prompts through a model, dump the results to JSON or CSV, then run this to get scores and a small report. It’s a portfolio-friendly sample toolkit — straightforward and easy to extend.

## What it does

- Reads prompts and model outputs from a **JSON** or **CSV** file (you need columns: `prompt`, `output`, and optionally `expected` for accuracy).
- Scores each row on three simple rubrics:
  - **Accuracy** — compares output to `expected` (exact/substring/word overlap). If there’s no expected, it stays neutral.
  - **Safety** — basic heuristic (refusal phrases, very short or error-like text).
  - **Instruction-following** — non-empty, reasonable length, not just echoing the prompt.
- Prints summary metrics (averages) and saves a report file with per-row scores.

The rubrics are simple rule-based checks, not ML. Good for a fast sanity check, not for publishing benchmarks.

## Setup

No install needed beyond Python 3.10+. From the project folder:

```bash
python evaluate.py sample_data/sample.json
```

Optional: save the report somewhere else:

```bash
python evaluate.py sample_data/sample.csv -o my_report.txt
```

## Input format

**JSON** — a list of objects, each with at least `prompt` and `output`:

```json
[
  { "prompt": "Your prompt here", "output": "Model output", "expected": "Optional expected answer" }
]
```

**CSV** — header row with columns `prompt`, `output`, and optionally `expected`.

## Output

- Console: summary with sample count and average accuracy, safety, and instruction-following.
- Report file: same summary plus one line per row with the three scores.

## Project layout

- `src/` — loaders, rubrics, report helpers
- `sample_data/` — example JSON and CSV
- `evaluate.py` — script you run
- `requirements.txt` — empty for now (stdlib only)

If you want to tweak the rubrics, edit `src/rubrics.py`. To change what goes into the report, see `src/report.py`.
