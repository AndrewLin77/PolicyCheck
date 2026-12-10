"""Load fine-tuned checkpoints (trained in notebooks/02_train_models.ipynb) and run inference.

    clf = Classifier("models/category")
    clf.predict(["We share your data with advertisers."])
    -> [{"labels": ["Third Party Sharing/Collection"], "probs": {...}}]
"""
import json
from pathlib import Path

import numpy as np
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

DEFAULT = 0.5  # threshold for labels without a tuned one


def apply_thresholds(probs, thresholds) -> np.ndarray:
    return (np.asarray(probs) >= np.asarray(thresholds)[None, :]).astype(int)


@torch.no_grad()
def predict_probs(model, tokenizer, texts, max_length, batch_size, device, multilabel) -> np.ndarray:
    """Sigmoid probabilities (multilabel) or softmax probabilities (single-label)."""
    model.eval()
    out = []
    for i in range(0, len(texts), batch_size * 2):
        enc = tokenizer(texts[i: i + batch_size * 2], truncation=True, max_length=max_length,
                        padding=True, return_tensors="pt").to(device)
        with torch.autocast(device.type, dtype=torch.bfloat16, enabled=device.type == "cuda"):
            logits = model(**enc).logits.float()
        out.append((torch.sigmoid(logits) if multilabel else torch.softmax(logits, -1)).cpu().numpy())
    return np.concatenate(out) if out else np.zeros((0, model.config.num_labels))


class Classifier:
    def __init__(self, checkpoint_dir: str | Path, device: str | None = None):
        checkpoint_dir = Path(checkpoint_dir)
        self.meta = json.loads((checkpoint_dir / "meta.json").read_text(encoding="utf-8"))
        self.labels = self.meta["labels"]
        self.multilabel = self.meta["multilabel"]
        self.thresholds = self.meta.get("thresholds") or [DEFAULT] * len(self.labels)
        self.device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))
        self.tokenizer = AutoTokenizer.from_pretrained(checkpoint_dir)
        self.model = AutoModelForSequenceClassification.from_pretrained(checkpoint_dir).to(self.device)

    def predict_proba(self, texts: list[str], batch_size: int = 16) -> np.ndarray:
        return predict_probs(self.model, self.tokenizer, texts, self.meta["max_length"],
                             batch_size, self.device, self.multilabel)

    def predict(self, texts: list[str], batch_size: int = 16) -> list[dict]:
        probs = self.predict_proba(texts, batch_size)
        if self.multilabel:
            hits = apply_thresholds(probs, self.thresholds)
            return [{"labels": [l for l, h in zip(self.labels, row_hits) if h],
                     "probs": _rounded(self.labels, row)}
                    for row, row_hits in zip(probs, hits)]
        return [{"label": self.labels[int(row.argmax())], "probs": _rounded(self.labels, row)}
                for row in probs]


def _rounded(labels: list[str], row: np.ndarray) -> dict[str, float]:
    return {l: round(float(p), 4) for l, p in zip(labels, row)}
