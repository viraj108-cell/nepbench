#!/usr/bin/env python3
"""Score a causal LM on nepbench minimal pairs.

A pair counts as correct when the model assigns the grammatical sentence a
higher total log-probability than the ungrammatical one.

    python eval/minimal_pairs.py --model <hf-model-id> [--include-disputed]
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

ROOT = Path(__file__).resolve().parent.parent


@torch.no_grad()
def sentence_logprob(model, tok, text, device):
    ids = tok(text, return_tensors="pt").input_ids.to(device)
    if tok.bos_token_id is not None and ids[0, 0].item() != tok.bos_token_id:
        bos = torch.tensor([[tok.bos_token_id]], device=device)
        ids = torch.cat([bos, ids], dim=1)
    logits = model(ids).logits[:, :-1]
    targets = ids[:, 1:]
    logp = torch.log_softmax(logits.float(), dim=-1).gather(-1, targets.unsqueeze(-1))
    return logp.sum().item()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--include-disputed", action="store_true")
    args = ap.parse_args()

    device = "cuda" if torch.cuda.is_available() else "cpu"
    tok = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForCausalLM.from_pretrained(args.model).to(device).eval()

    right, total = defaultdict(int), defaultdict(int)
    for path in sorted((ROOT / "data").glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            item = json.loads(line)
            if item.get("disputed") and not args.include_disputed:
                continue
            g = sentence_logprob(model, tok, item["good"], device)
            b = sentence_logprob(model, tok, item["bad"], device)
            total[item["phenomenon"]] += 1
            right[item["phenomenon"]] += int(g > b)

    n = sum(total.values())
    if n == 0:
        print("No items found.")
        return
    print(f"{args.model}: {sum(right.values()) / n:.3f} on {n} pairs")
    for p in sorted(total):
        print(f"  {p:15s} {right[p] / total[p]:.3f}  ({total[p]})")


if __name__ == "__main__":
    main()
