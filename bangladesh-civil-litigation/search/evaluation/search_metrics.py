#!/usr/bin/env python3
"""
Evaluation metric computation: Mean Reciprocal Rank (MRR) and NDCG@10.
"""
def compute_mrr(retrieved_ids, ground_truth_ids):
    for idx, rid in enumerate(retrieved_ids):
        if rid in ground_truth_ids:
            return 1.0 / (idx + 1)
    return 0.0

if __name__ == '__main__':
    print("MRR calculation test:", compute_mrr(["A", "LEG-CPC-SEC-11"], ["LEG-CPC-SEC-11"]))
