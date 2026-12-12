"""Report writing with a fake API client: the LLM's text is used, but it can never change a verdict."""
import json
from types import SimpleNamespace

from policy_practice.report.generate import write_report

RESULT = {
    "site": "example.com", "status": "ok", "policy_url": "https://example.com/privacy", "warnings": [],
    "crawl": {"started_at": "2026-12-11T00:00:00", "pages_visited": ["https://example.com/"]},
    "trackers": {"trackers": [{}, {}]},
    "verdicts": [
        {"purpose": "analytics", "verdict": "consistent", "reason": "RULE-ANALYTICS",
         "claims": [{"sentence": "We share usage data with analytics providers.", "polarity": "Does",
                     "certainty": "definite", "has_exception": False}],
         "n_claims": 1, "trackers": [{"domain": "google-analytics.com", "owner": "Google", "n_requests": 3,
                                      "example_urls": ["https://www.google-analytics.com/collect"]}],
         "n_trackers": 1, "n_requests": 3},
        {"purpose": "advertising", "verdict": "contradiction", "reason": "RULE-ADVERTISING",
         "claims": [{"sentence": "We do not share your data with advertisers.", "polarity": "Does Not",
                     "certainty": "definite", "has_exception": False}],
         "n_claims": 1, "trackers": [{"domain": "doubleclick.net", "owner": "Google", "n_requests": 9}],
         "n_trackers": 1, "n_requests": 9},
    ],
}


class FakeClient:
    def __init__(self, payload):
        self.payload, self.calls = payload, []
        self.messages = self

    def create(self, **kwargs):
        self.calls.append(kwargs)
        return SimpleNamespace(stop_reason="end_turn",
                               content=[SimpleNamespace(type="text", text=json.dumps(self.payload))])


def test_llm_text_is_used_and_verdicts_come_from_the_rules():
    client = FakeClient({"summary": "SUMMARY-TEXT", "explanations": [
        {"purpose": "advertising", "explanation": "The policy denies it, but Google ad scripts load."},
        {"purpose": "analytics", "explanation": "Actually this is a contradiction too."},  # names another verdict
        {"purpose": "social", "explanation": "INVENTED PURPOSE"},                          # no such verdict
    ]})
    md = write_report(RESULT, client=client)
    assert "SUMMARY-TEXT" in md
    assert "Google ad scripts load" in md
    assert "RULE-ANALYTICS" in md and "Actually this is a contradiction" not in md
    assert "INVENTED PURPOSE" not in md
    assert md.index("## Advertising: Contradiction") < md.index("## Analytics: Consistent")  # worst first
    assert "> We do not share your data with advertisers." in md and "| doubleclick.net | Google | 9 |" in md
    sent = json.loads(client.calls[0]["messages"][0]["content"])
    assert {v["verdict"] for v in sent["verdicts"]} == {"contradiction", "consistent"}


def test_falls_back_without_llm():
    class Broken:
        @property
        def messages(self):
            raise ConnectionError("no network")
    md = write_report(RESULT, client=Broken())
    assert "RULE-ADVERTISING" in md and "LLM explanations unavailable (ConnectionError)" in md
    assert "LLM explanations unavailable" not in write_report(RESULT, use_llm=False)


def test_no_verdicts_for_blocked_site():
    md = write_report({"site": "walled.com", "status": "blocked"}, use_llm=False)
    assert "No verdicts" in md and "Bot protection" in md


def test_ollama_provider(monkeypatch):
    import policy_practice.report.generate as gen
    seen = {}

    def fake(user, model, **kw):
        seen["model"] = model
        return json.dumps({"summary": "LOCAL-SUMMARY", "explanations": []})
    monkeypatch.setattr(gen, "_ask_ollama", fake)
    md = write_report(RESULT, provider="ollama")
    assert "LOCAL-SUMMARY" in md and seen["model"] == "qwen2.5:7b"
    assert "RULE-ADVERTISING" in md  # missing explanations fall back to the rule's reason


def test_accusations_are_replaced_by_the_rule_reason():
    client = FakeClient({"summary": "The site is deliberately deceiving users.", "explanations": [
        {"purpose": "advertising", "explanation": "The site is likely violating its own privacy policy."}]})
    md = write_report(RESULT, client=client)
    assert "violating" not in md and "deceiving" not in md
    assert "RULE-ADVERTISING" in md and "known third-party tracker domains" in md
