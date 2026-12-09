"""Find the privacy policy link on a page and save the policy HTML."""


def find_policy_link(page_html: str, base_url: str) -> str | None:
    raise NotImplementedError


def save_policy(url: str, out_dir: str) -> str:
    raise NotImplementedError
