"""Write a per-site report from verdicts, quoted policy sentences, and tracker evidence.
The LLM explains findings; it never changes or adds verdicts."""


def generate_report(site: str, verdicts: list[dict]) -> str:
    raise NotImplementedError
