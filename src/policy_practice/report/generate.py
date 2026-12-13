"""Write a per-site report from verdicts, quoted policy sentences, and tracker evidence.
The LLM explains findings; it never changes or adds verdicts.

    from policy_practice.report.generate import write_report
    md = write_report(result)                 # result: results/sites/<site>.json, loaded
    md = write_report(result, use_llm=False)  # template text only, no LLM call

Providers (configs/pipeline.yaml, report.provider):
    ollama      free, local: `ollama pull qwen2.5:7b`, with the Ollama app running (default)
    anthropic   Claude via the API: `ant auth login` or ANTHROPIC_API_KEY (paid)

How the LLM is kept from changing verdicts: it returns JSON with one plain-language explanation
per purpose (plus a short summary). The code writes everything else itself: the verdict labels,
the quoted policy sentences and the tracker tables. Explanations for purposes that have no verdict
are dropped. An explanation that names a different verdict label is replaced by the rule's own
reason. If the LLM is not available or fails, the rule's reason is used, so a report is always written.
"""
import json
import re

from policy_practice.trackers import evidence

DEFAULT_PROVIDER = "ollama"
DEFAULT_MODELS = {"ollama": "qwen2.5:7b", "anthropic": "claude-sonnet-5-5"}
OLLAMA_URL = "http://localhost:11434/api/chat"

LABELS = {
    "contradiction": "Contradiction",
    "likely_contradiction": "Likely contradiction",
    "consistent": "Consistent",
    "unverifiable": "Unverifiable",
    "undisclosed": "Undisclosed",
}
MEANING = {
    "contradiction": "the policy definitely says it does not share data for this purpose, yet the site loads such trackers",
    "likely_contradiction": "the policy denies sharing for this purpose, but the denial is hedged or has an exception",
    "consistent": "the policy discloses sharing for this purpose, and the site loads such trackers",
    "unverifiable": "the policy only talks about this sharing vaguely, so it can't be checked",
    "undisclosed": "the site loads trackers for this purpose, but the policy says nothing about it",
}
ORDER = ["contradiction", "likely_contradiction", "undisclosed", "unverifiable", "consistent"]

SYSTEM = """You explain the findings of an automated audit that compares a website's privacy policy \
with the third-party trackers its pages actually loaded. Fixed rules have already decided one verdict \
per purpose (advertising, analytics, ...). You are given those verdicts, the policy sentences behind \
them, and the trackers observed.

Your job is to explain each verdict to a non-expert reader in 2-4 sentences: what the policy says \
(quote or paraphrase the given sentences), what the site was seen doing (name the main tracker companies), \
and why that leads to the verdict. Rules:
- Never change, soften, upgrade or question a verdict, and never add verdicts or purposes.
- Use only the evidence given. Do not guess what the company "really" does or why.
- For contradictions, describe the mismatch factually; do not call it illegal or deliberate.
- Mention the limits only where they matter: one crawl from the US, without consent clicks, \
and the classifiers can misread a sentence.
The summary is 1-3 sentences on the site overall."""


def _facts(result: dict) -> dict:
    """The compact evidence the LLM sees."""
    return {
        "site": result["site"],
        "pages_visited": result.get("crawl", {}).get("pages_visited", []),
        "verdicts": [{
            "purpose": v["purpose"],
            "verdict": v["verdict"],
            "verdict_meaning": MEANING.get(v["verdict"], ""),
            "rule_reason": v["reason"],
            "policy_sentences": [{"text": c["sentence"], "polarity": c["polarity"], "certainty": c["certainty"],
                                  "has_exception": c["has_exception"]} for c in v["claims"]],
            "n_policy_sentences": v.get("n_claims", len(v["claims"])),
            "trackers": [{"domain": t["domain"], "company": t.get("owner"), "requests": t.get("n_requests")}
                         for t in v["trackers"]],
            "n_tracker_domains": v.get("n_trackers", len(v["trackers"])),
        } for v in result.get("verdicts", [])],
    }


SCHEMA = {
    "type": "object",
    "properties": {
        "summary": {"type": "string"},
        "explanations": {"type": "array", "items": {
            "type": "object",
            "properties": {"purpose": {"type": "string"}, "explanation": {"type": "string"}},
            "required": ["purpose", "explanation"], "additionalProperties": False}},
    },
    "required": ["summary", "explanations"],
    "additionalProperties": False,
}


def _ask_anthropic(user: str, model: str, client=None) -> str:
    if client is None:
        import anthropic
        client = anthropic.Anthropic()
    response = client.messages.create(
        model=model,
        max_tokens=4000,
        system=SYSTEM,
        output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMA}},
        messages=[{"role": "user", "content": user}],
    )
    if response.stop_reason != "end_turn":
        raise RuntimeError(f"LLM stopped early: {response.stop_reason}")
    return next(b.text for b in response.content if b.type == "text")


def _ask_ollama(user: str, model: str, url: str = OLLAMA_URL, timeout: float = 300) -> str:
    import urllib.request
    body = {"model": model, "stream": False, "format": SCHEMA,  # Ollama constrains output to the schema
            "options": {"temperature": 0, "num_ctx": 8192},
            "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]}
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read())
    if data.get("done_reason") not in (None, "stop"):
        raise RuntimeError(f"LLM stopped early: {data.get('done_reason')}")
    return data["message"]["content"]


def llm_explanations(result: dict, provider: str = DEFAULT_PROVIDER, model: str | None = None, client=None) -> dict:
    """{"summary": str, "explanations": {purpose: text}} from the LLM. Raises if it is unavailable.
    client: an Anthropic-like client (tests pass a fake; it forces the anthropic code path)."""
    user = json.dumps(_facts(result), ensure_ascii=False, indent=1)
    if client is not None or provider == "anthropic":
        text = _ask_anthropic(user, model or DEFAULT_MODELS["anthropic"], client)
    elif provider == "ollama":
        text = _ask_ollama(user, model or DEFAULT_MODELS["ollama"])
    else:
        raise ValueError(f"unknown report provider {provider!r} (use ollama or anthropic)")
    data = json.loads(text)
    return {"summary": data["summary"],
            "explanations": {e["purpose"]: e["explanation"] for e in data["explanations"]}}


# Accusations the evidence can't support (the prompt forbids them; small local models still
# write them): text using these words is replaced by the rule's own reason.
_ACCUSES = re.compile(r"\b(violat\w*|illegal\w*|unlawful\w*|deliberate\w*|intentional\w*|"
                      r"lie|lies|lying|deceiv\w*|deceptive\w*|breach\w*)\b", re.I)


def _names_other_verdict(text: str, verdict: str) -> bool:
    """True if the text calls the finding by another verdict's label (e.g. "consistent" for a contradiction)."""
    t = text.lower()
    own = LABELS[verdict].lower()
    for v, label in LABELS.items():
        label = label.lower()
        if v == verdict or label in own:
            continue
        if re.search(rf"\b{re.escape(label)}\b", t.replace(own, " ")):
            return True
    return False


def write_report(result: dict, use_llm: bool = True, provider: str = DEFAULT_PROVIDER,
                 model: str | None = None, client=None) -> str:
    """Markdown report for one site's pipeline result."""
    site = result["site"]
    lines = [f"# Privacy policy vs. practice: {site}", ""]
    crawl = result.get("crawl", {})
    meta = [f"Crawled {crawl.get('started_at', '?')[:10]}" if crawl else None,
            f"[privacy policy]({result['policy_url']})" if result.get("policy_url") else None,
            f"{len(crawl.get('pages_visited', []))} pages visited" if crawl else None]
    lines += [" · ".join(m for m in meta if m), ""]

    if result["status"] != "ok":
        why = {"blocked": "Bot protection served a challenge page instead of the site, so what it loads is unknown.",
               "no_policy": "No privacy policy could be found, so there is nothing to compare against.",
               "error": f"The pipeline failed: {result.get('error', '')}"}.get(result["status"], result["status"])
        return "\n".join(lines + ["**No verdicts.** " + why, ""])

    verdicts = sorted(result["verdicts"], key=lambda v: ORDER.index(v["verdict"]) if v["verdict"] in ORDER else 99)
    llm, note = None, None
    if use_llm and verdicts:
        try:
            llm = llm_explanations(result, provider=provider, model=model, client=client)
        except Exception as e:  # LLM not running, no key, bad JSON: fall back to the rules' own wording
            note = f"LLM explanations unavailable ({type(e).__name__}); the rule-based reasons are shown instead."

    t = result.get("trackers", {})
    summary = llm["summary"] if llm and not _ACCUSES.search(llm["summary"]) else (
        f"The site's pages contacted {len(t.get('trackers', []))} known third-party tracker domains. "
        + (" ".join(f"{v['purpose'].capitalize()}: {LABELS[v['verdict']].lower()}." for v in verdicts)
           or "None of them map to a purpose the policy could be checked against."))
    lines += ["## Summary", "", summary, ""]
    if verdicts:
        lines += ["| Purpose | Verdict | Tracker domains | Requests | Policy sentences |", "|---|---|---|---|---|"]
        lines += [f"| {v['purpose']} | **{LABELS[v['verdict']]}** | {v['n_trackers']} | {v['n_requests']} | {v['n_claims']} |"
                  for v in verdicts]
        lines.append("")

    for v in verdicts:
        text = (llm or {}).get("explanations", {}).get(v["purpose"]) if llm else None
        if not text or _names_other_verdict(text, v["verdict"]) or _ACCUSES.search(text):
            text = v["reason"]
        lines += [f"## {v['purpose'].capitalize()}: {LABELS[v['verdict']]}", "",
                  f"*{LABELS[v['verdict']]}: {MEANING[v['verdict']]}.*", "", text, ""]
        if v["claims"]:
            lines += ["**What the policy says**", ""]
            for c in v["claims"]:
                tags = [c["polarity"].lower(), c["certainty"]] + (["has exception"] if c["has_exception"] else [])
                lines.append(f"> {c['sentence']}  \n> — *{', '.join(tags)}*")
                lines.append("")
            if v["n_claims"] > len(v["claims"]):
                lines += [f"*…and {v['n_claims'] - len(v['claims'])} more.*", ""]
        if v["trackers"]:
            lines += ["**What the site loaded**", ""]
            if v.get("evidence"):
                lines += [f"Of these trackers, {evidence.describe(v['evidence'])}. Loading alone shows "
                          "only that the browser contacted the company; a user ID, a long-lived cookie or the "
                          "page URL shows that data about the visit reached it.", ""]
            lines += ["| Domain | Company | Requests | Data seen | Example |", "|---|---|---|---|---|"]
            for tr in v["trackers"]:
                ex = (tr.get("example_urls") or [""])[0]
                lines.append(f"| {tr['domain']} | {tr.get('owner') or '?'} | {tr.get('n_requests', '')} | "
                             f"{_seen(tr)} | {'`' + ex[:80] + '`' if ex else ''} |")
            if v["n_trackers"] > len(v["trackers"]):
                lines.append(f"| *…{v['n_trackers'] - len(v['trackers'])} more* | | | | |")
            lines.append("")

    lines += ["## How this was checked", "",
              "One automated visit to the homepage and a few internal pages from the US, without "
              "accepting or rejecting cookie banners. Third-party domains were mapped to companies and "
              "purposes with DuckDuckGo Tracker Radar. Policy sentences were classified by fine-tuned "
              "PrivBERT models plus rules for hedges and exceptions, and the verdicts come from fixed "
              "rules. The explanations above were written by an LLM from that evidence only. A "
              "classifier can misread a sentence, so treat each contradiction as a lead to check, not a finding.", ""]
    for w in result.get("warnings", []):
        lines.append(f"- Warning: {w}")
    if note:
        lines.append(f"- Note: {note}")
    return "\n".join(lines).rstrip() + "\n"


def generate_report(site: str, verdicts: list[dict], **kwargs) -> str:
    """Kept for the original stub's signature: a report from verdicts alone."""
    return write_report({"site": site, "status": "ok", "verdicts": verdicts}, **kwargs)


def _seen(tr: dict) -> str:
    """What the crawl saw this tracker receive, for the report table."""
    seen = []
    if tr.get("id_params"):
        seen.append("user ID (" + ", ".join(f"`{p}`" for p in tr["id_params"][:2]) + ")")
    if tr.get("n_sync_requests"):
        seen.append(f"{tr['n_sync_requests']} ID-sync requests")
    if tr.get("persistent_cookies"):
        seen.append("long-lived cookie (" + ", ".join(f"`{c}`" for c in tr["persistent_cookies"][:2]) + ")")
    if tr.get("sends_page_url"):
        seen.append("page URL")
    return "; ".join(seen) if seen else ("loaded only" if "evidence" in tr else "")
