"""Download unmodified Crossref RIS exports for the RESS manuscript revision.

Run with a network-enabled Python interpreter. No RIS content is synthesized.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import json
import time

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "article/revisions/ress-20261009/references"
DOIS = [
    "10.1016/j.ress.2022.108918",
    "10.1016/j.ress.2024.110086",
    "10.1016/j.ress.2025.110800",
    "10.1016/j.ress.2025.110879",
    "10.1016/j.ress.2025.110947",
    "10.1016/j.ress.2025.111346",
    "10.1016/j.ress.2025.112006",
    "10.1016/j.ress.2025.112073",
    "10.1016/j.scs.2026.107859",
]


def fetch(doi):
    stem = doi.replace("/", "_")
    base = "https://api.crossref.org/works/" + quote(doi, safe="")
    ris_url = base + "/transform/application%2Fx-research-info-systems"
    paths = [OUT / (stem + ".ris"), OUT / (stem + ".json")]
    provenance = []
    for url, path in zip([ris_url, base], paths):
        if path.exists():
            payload = path.read_bytes()
        else:
            request = Request(url, headers={"User-Agent": "KE01c-manuscript-reference-verification/1.0"})
            for attempt in range(5):
                try:
                    with urlopen(request, timeout=45) as response:
                        payload = response.read()
                    break
                except HTTPError as error:
                    if error.code not in (429, 502, 503, 504) or attempt == 4:
                        raise
                    time.sleep(min(5 * (attempt + 1), 20))
            if path.suffix == ".ris":
                text = payload.decode("utf-8")
                assert text.startswith("TY  - ") and "ER  -" in text
                assert doi.lower() in text.lower()
            else:
                assert json.loads(payload)["message"]["DOI"].lower() == doi
            path.write_bytes(payload)
        provenance.append({"url": url, "file": str(path.relative_to(ROOT)), "sha256": sha256(payload).hexdigest()})
    metadata = json.loads(paths[1].read_bytes())["message"]
    print(doi, metadata["title"][0], flush=True)
    return {"doi": doi, "source": "Crossref online RIS export of publisher-deposited metadata", "unmodified_download": True, "files": provenance}


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=1) as pool:
        records = list(pool.map(fetch, DOIS))
    (OUT / "download-provenance.json").write_text(json.dumps({"retrieved_at": datetime.now(timezone.utc).isoformat(), "records": records}, indent=2) + "\n")
