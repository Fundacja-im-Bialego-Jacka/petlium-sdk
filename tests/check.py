"""Run a client probe against a loopback server without a real partner key."""

import json
import os
import subprocess
import sys
import threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

ID = "a12345678901234567890123"
CURSOR = "a+b=/&"
record = dict(id=ID, name="Pies", status="active", names={"pl": "Pies"},
              replaced_by=[], external_refs=[], merged_into=None)
species = dict(record, has_breeds=True, taxa=[])
breed = dict(record, species_id=ID, kind="mixed")
taxon = dict(record, scientific_name="Canis", rank="genus", synonyms=[], parent=None, authorship=None)
catalog = dict(species_id=ID, covered=False, coverage="unavailable", evidence_status="unknown",
               completeness="unknown", source_url=None, additional_source_urls=[], verified_on=None,
               note=None, data=[], next_cursor=None)
filters = {"q": "żółć & +", "has_breeds": "true", "lang": "pl", "limit": "1"}
cases = [
    ("species", filters, 200, dict(data=[species], next_cursor=CURSOR)),
    ("species", dict(filters, cursor=CURSOR), 200, dict(data=[], next_cursor=None)),
    (f"species/{ID}", {"lang": "pl"}, 200, species),
    (f"species/{ID}/breeds", {"kind": "mixed"}, 200, dict(data=[breed], next_cursor=None)),
    (f"breeds/{ID}", {}, 200, breed),
    ("taxa", {"rank": "genus"}, 200, dict(data=[taxon], next_cursor=None)),
    (f"taxa/{ID}", {}, 200, taxon),
    (f"species/{ID}/blood-groups", {"group_id": "a/b"}, 200, catalog),
    ("animal-colors", {"breed_id": ID, "category": "coat", "strict": "true"}, 200,
     dict(species_id=ID, breed_id=ID, fallback=False, next_cursor=None,
          data=[dict(id="coat-color-black", name="Black", names={"en": "Black"}, category="coat",
                     sources=[dict(system="fixture", kind="observed", url="https://example.org")])])),
    *[
        (path, {"species_id": ID, "lang": "pl", "limit": "1"}, 200,
         dict(data=[dict(species_id=ID, breed_id=breed, sources=["fixture"], **facts)], next_cursor=CURSOR))
        for path, breed, facts in [
            ("animal-measurements", ID, dict(median_kg=10.5, sample_size=40)),
            ("animal-sizes", None, dict(code="small", min_kg=0)),
            ("life-expectancy", ID, dict(years_at_birth=12.1)),
            ("life-stages", None, dict(min_months=0, max_months_exclusive=6)),
            ("coat-types", ID, dict(code="short")),
            ("eye-colors", ID, dict(code="blue", names={"pl": "Niebieski"})),
            ("distinctive-features", None, dict(code="scar")),
        ]
    ],
    ("species", {}, 429, {"error": {"code": "rate_limited", "message": "Wait"}}),
    ("species", {}, 302, {}),
]
spec = json.loads((Path(__file__).resolve().parents[1] / "openapi/petlium.json").read_text())
paths = {path.replace("{id}", ID) for path, item in spec["paths"].items() if "get" in item}
if paths != {"/v1/" + case[0] for case in cases}:
    raise RuntimeError("Update the probes to cover the OpenAPI paths")
seen = []


class Handler(BaseHTTPRequestHandler):
    expected_auth = "Bearer sdk-test"

    def log_message(self, *args):
        pass

    def do_GET(self):
        index = len(seen)
        seen.append(self.path)
        if index >= len(cases):
            return self.send_error(500)
        path, query, status, body = cases[index]
        url = urlsplit(self.path)
        if (self.headers.get("Authorization") != self.expected_auth
                or "X-API-Key" in self.headers or url.path != "/v1/" + path
                or parse_qs(url.query, keep_blank_values=True) != {k: [v] for k, v in query.items()}):
            print("Unexpected request", self.path, file=sys.stderr)
            seen.append("mismatch")
            return self.send_error(400)
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        if status == 429:
            self.send_header("Retry-After", "17")
        if status == 302:
            self.send_header("Location", "/unexpected")
        self.end_headers()
        self.wfile.write(json.dumps(body, ensure_ascii=False).encode())


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        env = dict(os.environ, PETLIUM_API_KEY="sdk-test",
                   PETLIUM_API_URL=f"http://127.0.0.1:{server.server_port}")
        for key in ("sdk-test", None, ""):
            seen.clear()
            if key is None:
                env.pop("PETLIUM_API_KEY", None)
            else:
                env["PETLIUM_API_KEY"] = key
            Handler.expected_auth = f"Bearer {key}" if key else None
            subprocess.run(sys.argv[1:], env=env, check=True, timeout=180)
            if len(seen) != len(cases) or "mismatch" in seen:
                raise SystemExit(f"Unexpected requests: {seen}")
        print(f"{sys.argv[1]} passed {len(cases)} requests with a key, without a key and with an empty key")
