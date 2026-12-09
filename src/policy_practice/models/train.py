"""Fine-tune PrivBERT for one task. Same code for all three; only the labels differ.

Usage: python -m policy_practice.models.train --task category
"""
import argparse


def train(task: str, config_path: str = "configs/train.yaml"):
    raise NotImplementedError


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", choices=["category", "polarity", "recipient"], required=True)
    ap.add_argument("--config", default="configs/train.yaml")
    args = ap.parse_args()
    train(args.task, args.config)
