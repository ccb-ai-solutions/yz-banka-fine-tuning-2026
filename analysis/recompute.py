#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Rebuilds every table of the study from the per-question results in results/, without any API call.

    python analysis/recompute.py                   # prints the tables
    python analysis/recompute.py --json out.json   # also writes the numbers

Python 3.9+, standard library only. Differences are paired over questions; the 95% intervals are percentile
bootstrap intervals (10,000 resamples of the questions, seed 20261110), as in the study.
"""
from __future__ import annotations

import argparse
import json
import random
import statistics
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
N_BOOT, SEED = 10000, 20261110
MODELS = ["base", "lora-ref05", "lora-p4", "lora-p4-tok", "lora-p4-qlora", "lora-p4-n1000", "lora-p4-n250",
          "lora-teacher-qwen", "lora-teacher-glm"]
PAIRS = [("lora-ref05", "lora-p4", "the partly answerable round"), ("lora-p4", "lora-p4-tok", "token loss"),
         ("lora-p4", "lora-p4-qlora", "QLoRA"), ("lora-p4", "lora-p4-n1000", "1,000 examples"),
         ("lora-p4", "lora-p4-n250", "250 examples"), ("lora-teacher-qwen", "lora-teacher-glm", "GLM-5.3 as teacher")]
TRBENCH = ["base", "base-reasoning", "lora-r16", "lora-refall", "lora-ref10", "lora-ref05", "lora-refall-tok",
           "lora-p4", "lora-p4-tok", "lora-teacher-qwen", "lora-teacher-glm", "lora-p4-n1000", "lora-p4-n250",
           "lora-p4-qlora"]


def read(name: str) -> list[dict]:
    with open(HERE / "results" / name, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def paired(a: dict, b: dict) -> dict:
    items = sorted(set(a) & set(b))
    d = [b[i] - a[i] for i in items]
    rng = random.Random(SEED)
    boots = sorted(sum(d[rng.randrange(len(d))] for _ in d) / len(d) for _ in range(N_BOOT))
    return {"n": len(items), "a": 100 * sum(a[i] for i in items) / len(items),
            "b": 100 * sum(b[i] for i in items) / len(items), "diff": 100 * sum(d) / len(d),
            "lo": 100 * boots[int(0.025 * N_BOOT)], "hi": 100 * boots[int(0.975 * N_BOOT) - 1]}


def ci(p: dict) -> str:
    s = lambda x: ("+" if x > 0 else "−" if x < 0 else "") + f"{abs(x):.1f}"  # noqa: E731
    return f"{s(p['diff'])} [{s(p['lo'])}, {s(p['hi'])}]"


def pct(xs: list) -> float:
    return 100 * sum(xs) / len(xs)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--json", help="also write the numbers to this file")
    a = ap.parse_args(argv)
    out: dict = {}
    checks = defaultdict(dict)                        # model -> id -> row
    for r in read("checks.jsonl"):
        checks[r["model"]][r["id"]] = r
    val = lambda m: [r for r in checks[m].values() if r["split"] == "validation"]  # noqa: E731
    tst = lambda m: {k: r for k, r in checks[m].items() if r["split"].startswith("test_")}  # noqa: E731

    print("## Validation (310 questions), deterministic checks: the choice\n")
    print("| Model | Correct | Refusal questions right | Wrong refusals |\n|---|---|---|---|")
    out["validation"] = {}
    for m in MODELS:
        v = val(m)
        ref = [r for r in v if r["kind"] == "refusal"]
        ans = [r for r in v if r["kind"] == "answer"]
        row = {"correct": pct([r["correct"] for r in v]), "refusal_right": sum(r["correct"] for r in ref),
               "refusal_n": len(ref), "wrong_refusals": sum(bool(r["false_refusal"]) for r in ans), "answer_n": len(ans)}
        out["validation"][m] = row
        print(f"| {m} | {row['correct']:.1f}% | {row['refusal_right']} / {row['refusal_n']} | "
              f"{row['wrong_refusals']} / {row['answer_n']} |")

    print("\n## Test splits (695 questions), deterministic checks\n")
    print("| Model | Correct | vs base | Without partly answerable (649) vs base | Partly answerable (46) |\n"
          "|---|---|---|---|---|")
    out["tests"] = {}
    base = {k: float(r["correct"]) for k, r in tst("base").items()}
    for m in MODELS:
        t = {k: float(r["correct"]) for k, r in tst(m).items()}
        np_ = {k: v for k, v in t.items() if tst(m)[k]["kind"] != "partly"}
        pt = [v for k, v in t.items() if tst(m)[k]["kind"] == "partly"]
        row = {"correct": pct(list(t.values())), "partly": pct(pt), "n": len(t)}
        if m != "base":
            row["vs_base"] = paired(base, t)
            row["vs_base_without_partly"] = paired({k: base[k] for k in np_}, np_)
        out["tests"][m] = row
        print(f"| {m} | {row['correct']:.1f}% | {ci(row['vs_base']) if m != 'base' else '–'} | "
              f"{ci(row['vs_base_without_partly']) if m != 'base' else '–'} | {row['partly']:.1f}% |")

    print("\n## Head to head on the test splits (b − a, points, deterministic checks)\n")
    print("| Question | a | b | b − a [95% CI] |\n|---|---|---|---|")
    out["pairs"] = {}
    for x, y, q in PAIRS:
        p = paired({k: float(r["correct"]) for k, r in tst(x).items()},
                   {k: float(r["correct"]) for k, r in tst(y).items()})
        out["pairs"][q] = p
        print(f"| {q} | {x} | {y} | {ci(p)} |")

    judge = defaultdict(dict)
    for r in read("judge.jsonl"):
        judge[r["model"]][r["id"]] = r
    print("\n## The judge on the test splits (Claude Opus 5.5, blind)\n")
    out["judge"] = {}
    for x, y in (("base", "lora-p4"), ("lora-teacher-qwen", "lora-teacher-glm")):
        p = paired({k: r["correctness"] for k, r in judge[x].items()}, {k: r["correctness"] for k, r in judge[y].items()})
        res = {"overall": p, "unsupported": {}, "contradicted": {}, "verdicts": {}}
        for m in (x, y):
            answered = [r for r in judge[m].values() if not r["refusal"]]
            res["unsupported"][m] = [sum(r["has_unsupported_claim"] for r in answered), len(answered)]
            res["contradicted"][m] = [sum(r["has_contradicted_claim"] for r in answered), len(answered)]
            res["verdicts"][m] = dict(sorted(Counter(r["verdict"] for r in judge[m].values()).items()))
        print(f"{x} → {y}: {p['a']:.1f}% → {p['b']:.1f}%, {ci(p)}")
        for lab in ("unsupported", "contradicted"):
            u = res[lab]
            print(f"  answers holding {'an' if lab[0] in 'aeiou' else 'a'} {lab} claim: {u[x][0]}/{u[x][1]} ({100 * u[x][0] / u[x][1]:.0f}%) → "
                  f"{u[y][0]}/{u[y][1]} ({100 * u[y][0] / u[y][1]:.0f}%)")
        if (x, y) == ("base", "lora-p4"):
            for sp in ("test_your_documents", "test_new_documents"):
                ks = [k for k, r in judge[x].items() if r["split"] == sp]
                q = paired({k: judge[x][k]["correctness"] for k in ks}, {k: judge[y][k]["correctness"] for k in ks})
                res[sp] = q
                print(f"  {sp} ({q['n']}): {q['a']:.1f}% → {q['b']:.1f}%, {ci(q)}")
            kinds = {k: checks["base"][k]["kind"] for k in judge[x]}
            res["by_kind"] = {}
            for kind in ("answer", "refusal", "partial", "partly"):
                ks = [k for k in judge[x] if kinds[k] == kind]
                res["by_kind"][kind] = {"n": len(ks), x: pct([judge[x][k]["correctness"] for k in ks]),
                                        y: pct([judge[y][k]["correctness"] for k in ks])}
                print(f"  {kind} ({len(ks)}): {res['by_kind'][kind][x]:.1f}% → {res['by_kind'][kind][y]:.1f}%")
            print(f"  verdicts {x}: {res['verdicts'][x]}\n  verdicts {y}: {res['verdicts'][y]}")
        out["judge"][f"{x} → {y}"] = res
    toks = defaultdict(list)
    for r in read("answers.jsonl"):
        if r["split"].startswith("test_"):
            toks[r["model"]].append(r["output_tokens"])
    out["tokens_tests"] = {m: sum(v) / len(v) for m, v in toks.items()}
    print(f"output tokens per answer on the test splits: " + ", ".join(f"{m} {v:.0f}" for m, v in out["tokens_tests"].items()))

    print("\n## trbench (100 RAG questions of YZ Saha Testi 2026, the judge, repeat 0)\n")
    print("| Model | Correct | vs base | Wrong refusals | Answers with an unsupported claim | Tokens per answer |\n"
          "|---|---|---|---|---|---|")
    trb = defaultdict(dict)
    for r in read("trbench.jsonl"):
        trb[r["model"]][r["id"]] = r
    out["trbench"] = {}
    b0 = {k: r["correctness"] for k, r in trb["base"].items()}
    for m in TRBENCH:
        t = {k: r["correctness"] for k, r in trb[m].items()}
        answered = [r for r in trb[m].values() if not r["refusal"]]
        row = {"correct": pct(list(t.values())), "wrong_refusals": sum(r["verdict"] == "refused_incorrectly"
                                                                       for r in trb[m].values()),
               "unsupported": [sum(r["has_unsupported_claim"] for r in answered), len(answered)],
               "tokens": sum(r["output_tokens"] for r in trb[m].values()) / len(trb[m])}
        if m != "base":
            row["vs_base"] = paired(b0, t)
        out["trbench"][m] = row
        print(f"| {m} | {row['correct']:.1f} | {ci(row['vs_base']) if m != 'base' else '–'} | "
              f"{row['wrong_refusals']} | {row['unsupported'][0]}/{row['unsupported'][1]} | {row['tokens']:.0f} |")

    if (HERE / "results" / "builds.jsonl").exists():
        print("\n## The release builds on the test splits (deterministic checks, run again on 3 Dec 2026)\n")
        print("| Build | Correct | Difference (95% interval) | Same outcome | Tokens per answer |\n|---|---|---|---|---|")
        builds = defaultdict(dict)
        for r in read("builds.jsonl"):
            builds[r["model"]][r["id"]] = r
        p4 = {k: float(r["correct"]) for k, r in tst("lora-p4").items()}
        again = {k: float(r["correct"]) for k, r in builds["lora-p4-rerun"].items()}
        out["builds"] = {}
        for m in ("lora-p4-rerun", "merged", "gguf-q8", "gguf-q4"):
            got = {k: float(r["correct"]) for k, r in builds[m].items()}
            ref, against = (p4, "lora-p4, Phase 4 run") if m == "lora-p4-rerun" else (again, "lora-p4 run again")
            toks = [r["output_tokens"] for r in builds[m].values() if r.get("output_tokens") is not None]
            row = {"correct": pct(list(got.values())), "against": against, "vs": paired(ref, got),
                   "same_outcome": 100 * sum(ref[k] == got[k] for k in got) / len(got), "tokens": sum(toks) / len(toks)}
            out["builds"][m] = row
            print(f"| {m} | {row['correct']:.1f}% | {ci(row['vs'])} vs {against} | {row['same_outcome']:.1f}% | "
                  f"{row['tokens']:.0f} |")

    if (HERE / "results" / "general.jsonl").exists():
        print("\n## General skills: the multiple-choice sets of YZ Saha Testi 2026 (thinking off)\n")
        print("| Set | Questions | Base | lora-p4 | lora-p4 − base | No letter (base, lora-p4) | Median tokens (base, lora-p4) |\n"
              "|---|---|---|---|---|---|---|")
        gen = defaultdict(lambda: defaultdict(dict))
        for r in read("general.jsonl"):
            gen[r["set"]][r["model"]][r["id"]] = r
        out["general"] = {}
        for st in ("seneca_trbench", "global_mmlu_tr"):
            b = {k: float(r["correct"]) for k, r in gen[st]["base"].items()}
            l = {k: float(r["correct"]) for k, r in gen[st]["lora-p4"].items()}  # noqa: E741
            row = {"n": len(b), "base": pct(list(b.values())), "lora-p4": pct(list(l.values())), "vs_base": paired(b, l),
                   "invalid": {m: sum(r["invalid"] for r in gen[st][m].values()) for m in ("base", "lora-p4")},
                   "median_tokens": {m: statistics.median(r["output_tokens"] for r in gen[st][m].values()
                                                          if r["output_tokens"] is not None) for m in ("base", "lora-p4")}}
            out["general"][st] = row
            print(f"| {st} | {row['n']} | {row['base']:.1f}% | {row['lora-p4']:.1f}% | {ci(row['vs_base'])} | "
                  f"{row['invalid']['base']}, {row['invalid']['lora-p4']} | "
                  f"{row['median_tokens']['base']:.0f}, {row['median_tokens']['lora-p4']:.0f} |")

    hidden = json.loads((HERE / "results" / "hidden_test.json").read_text(encoding="utf-8"))
    out["hidden_test"] = hidden
    c, j = hidden["checks"]["base_vs_lora_p4"], hidden["judge"]["base_vs_lora_p4"]
    u = hidden["judge"]["answered_with_an_unsupported_claim"]
    print(f"\n## The hidden test ({hidden['questions']} questions, run once; totals only)\n")
    print(f"checks: {c['a']:.1f}% → {c['b']:.1f}%, {ci(c)}")
    print(f"judge:  {j['a']:.1f}% → {j['b']:.1f}%, {ci(j)}")
    print(f"answers holding an unsupported claim: {u['base'][0]}/{u['base'][1]} → {u['lora-p4'][0]}/{u['lora-p4'][1]}")
    print(f"output tokens per answer: {hidden['output_tokens_per_answer']}")
    if a.json:
        Path(a.json).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
