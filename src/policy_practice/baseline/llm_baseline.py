"""Zero/few-shot LLM classification on the OPP-115 test split (sample if needed).
Records predictions, cost per policy, and latency."""


def classify(task: str, texts: list[str], few_shot: bool = False):
    raise NotImplementedError
