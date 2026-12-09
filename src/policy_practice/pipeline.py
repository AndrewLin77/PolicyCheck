"""End-to-end pipeline for one site: crawl -> map trackers -> classify policy -> claims -> match -> report."""


def run_site(url: str, config_path: str = "configs/pipeline.yaml") -> dict:
    raise NotImplementedError
