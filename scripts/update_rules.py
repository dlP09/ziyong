#!/usr/bin/env python3
"""Merge upstream Loon rule sets into local rule/*.lsr files.

Preserves all existing local content. Only appends upstream rules that are
not already present (compared by rule type + value, ignoring policy and
trailing options such as no-resolve).
"""
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

UPSTREAM = "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/{name}/{name}.list"

# Local file (without .lsr) -> upstream rule set names to merge from.
# Files with no upstream equivalent (CapCut, Jable, MetaAI) are left untouched.
MAPPING = {
    "AI": ["OpenAI", "Claude", "Gemini", "Copilot"],
    "Apple": ["Apple"],
    "BiliBili": ["BiliBili"],
    "Cloudflare": ["Cloudflare"],
    "DouYin": ["DouYin"],
    "Facebook": ["Facebook"],
    "GaoDe": ["GaoDe"],
    "GitHub": ["GitHub"],
    "Google": ["Google"],
    "LAN": ["Lan"],
    "Spotify": ["Spotify"],
    "Telegram": ["Telegram"],
    "YouTube": ["YouTube"],
}

ALLOWED_TYPES = {
    "DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "DOMAIN-WILDCARD",
    "IP-CIDR", "IP-CIDR6", "IP-ASN", "GEOIP", "USER-AGENT", "URL-REGEX",
    "PROCESS-NAME", "DEST-PORT", "SRC-PORT", "SRC-IP-CIDR",
}

RULE_RE = re.compile(r"^([A-Z][A-Z0-9-]*),([^,\s]+)(?:,.*)?$")

def rule_key(line):
    m = RULE_RE.match(line.strip())
    if not m or m.group(1) not in ALLOWED_TYPES:
        return None
    return (m.group(1), m.group(2).lower())

def fetch(name):
    req = urllib.request.Request(UPSTREAM.format(name=name), headers={"User-Agent": "ziyong-rule-updater"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")

def main():
    root = Path(__file__).resolve().parent.parent
    total_added = 0
    for local_name, upstream_names in MAPPING.items():
        path = root / "rule" / f"{local_name}.lsr"
        if not path.exists():
            print(f"skip {local_name}: local file missing")
            continue
        existing_text = path.read_text(encoding="utf-8")
        existing_keys = {k for line in existing_text.splitlines() if (k := rule_key(line))}
        new_lines = []
        for upstream_name in upstream_names:
            try:
                upstream_text = fetch(upstream_name)
            except Exception as exc:
                print(f"warn {local_name}: failed to fetch {upstream_name}: {exc}", file=sys.stderr)
                continue
            for raw in upstream_text.splitlines():
                line = raw.strip()
                if not line or line.startswith("#"):
                    continue
                key = rule_key(line)
                if key is None or key in existing_keys:
                    continue
                # Drop any policy field from upstream; keep type,value[,no-resolve]
                parts = [p.strip() for p in line.split(",")]
                kept = parts[:2] + [p for p in parts[2:] if p == "no-resolve"]
                new_lines.append(",".join(kept))
                existing_keys.add(key)
        if new_lines:
            addition = (
                f"\n# --- Auto-merged from upstream blackmatrix7/ios_rule_script on {date.today().isoformat()} ---\n"
                + "\n".join(new_lines) + "\n"
            )
            path.write_text(existing_text.rstrip("\n") + "\n" + addition, encoding="utf-8")
            print(f"{local_name}: +{len(new_lines)} rules")
            total_added += len(new_lines)
        else:
            print(f"{local_name}: up to date")
    print(f"total added: {total_added}")

if __name__ == "__main__":
    main()
