#!/usr/bin/env python3
"""
onboarding-lint — static heuristic analyzer for CrowdStrike Falcon Foundry /
NG-SIEM custom log source onboarding runbooks.

Usage:
  python3 lint.py <runbook.md>

This is a HEURISTIC aid. It flags structural, sourcing-shape, and
convention problems. It cannot judge whether a cited page truly supports a
claim — that is the job of the human reviewer and the blind critic.

Exit code 0 in normal operation. Findings emitted as JSON to stdout.
"""

import sys
import json
import re
from pathlib import Path

KNOWLEDGE_BASE = Path(__file__).resolve().parents[3] / "02-knowledge"
RESEARCH_SOURCES = Path(__file__).resolve().parents[3] / "03-research" / "sources"

# Concrete-specific patterns: if a line contains one of these shapes it is a
# "concrete claim" that ought to be near a citation.
CONCRETE_PATTERNS = [
    (re.compile(r"\b(Settings|Configure|Navigate|Next-Gen SIEM|Data onboarding|"
                r"Fusion|Connectors?|Parsers?)\b.*>.*", re.I), "console-path"),
    (re.compile(r"`--?[a-zA-Z][\w-]+`"), "cli-flag"),
    (re.compile(r"\b/api/[\w./-]+"), "api-endpoint"),
    (re.compile(r"\bHEC\b|\bHTTP Event Collector\b"), "hec-reference"),
]

# A line "has a citation" if it (or an adjacent line) contains a URL, a
# knowledge-base path reference, or an explicit inference flag.
CITATION_RE = re.compile(
    r"https?://|`?02-knowledge/|\(per\b|inference[, ]|not (directly )?attested",
    re.I,
)

SECTION_HINTS = {
    "prerequisites": re.compile(r"prerequisit|permission|role|scope", re.I),
    "ingestion": re.compile(r"ingest|transport|collector|connector|hec|syslog|api", re.I),
    "parsing": re.compile(r"pars|normali[sz]|field map|data model|extract", re.I),
    "validation": re.compile(r"validat|verify|confirm.*(arriv|flow|pars)|search.*event", re.I),
}


class Finding:
    def __init__(self, severity, code, line, message):
        self.severity = severity  # "E" | "C" | "S" | "F" | "H" | "R"
        self.code = code
        self.line = line
        self.message = message


def _lines(text):
    return text.splitlines()


def check_required_sections(text):
    """H.NOPREREQ / H.NOVALIDATION / structural completeness."""
    findings = []
    lower = text.lower()
    if not SECTION_HINTS["prerequisites"].search(lower):
        findings.append(Finding("H", "H.NOPREREQ", 0,
            "No prerequisites/permissions/roles section detected. Runbooks should "
            "lead with required roles, API scopes, and network prerequisites."))
    if not SECTION_HINTS["validation"].search(lower):
        findings.append(Finding("H", "H.NOVALIDATION", 0,
            "No validation section detected. Add how to confirm data is arriving "
            "AND parsing correctly (e.g. an NG-SIEM search over the new events)."))
    if SECTION_HINTS["parsing"].search(lower) and not re.search(
            r"sample|example log|format|payload", lower):
        findings.append(Finding("E", "E.NOSAMPLE", 0,
            "Parsing/normalization guidance present but no representative sample or "
            "log format established. Parsing without a known format is a guess."))
    return findings


def check_uncited_concrete_claims(text):
    """C.UNCITED — concrete specifics with no nearby citation/inference flag."""
    findings = []
    lines = _lines(text)
    for i, line in enumerate(lines):
        for pat, kind in CONCRETE_PATTERNS:
            if pat.search(line):
                window = " ".join(lines[max(0, i - 1): i + 2])
                if not CITATION_RE.search(window):
                    findings.append(Finding("C", "C.UNCITED", i + 1,
                        f"Concrete {kind} claim without a nearby citation or "
                        f"'inference' flag: {line.strip()[:120]}"))
                break
    return findings


def check_citation_shape(text):
    """C.FABRICATED (heuristic) — URLs not recorded in 03-research/sources/."""
    findings = []
    recorded = ""
    if RESEARCH_SOURCES.exists():
        for f in RESEARCH_SOURCES.glob("**/*"):
            if f.is_file():
                try:
                    recorded += f.read_text(errors="ignore")
                except OSError:
                    pass
    urls = set(re.findall(r"https?://[^\s)`\]]+", text))
    for i, line in enumerate(_lines(text)):
        for url in re.findall(r"https?://[^\s)`\]]+", line):
            host = re.sub(r"https?://", "", url).split("/")[0]
            if recorded and url not in recorded and host not in recorded:
                findings.append(Finding("R", "C.FABRICATED", i + 1,
                    f"Cited URL not found in 03-research/sources/ — confirm it was "
                    f"actually retrieved, not constructed: {url}"))
    return findings, urls


def check_normalization(text):
    """S.TIMESTAMP — timestamp handling without timezone/format note."""
    findings = []
    for i, line in enumerate(_lines(text)):
        if re.search(r"timestamp|@timestamp|event.*time|_time\b", line, re.I):
            window = line.lower()
            if not re.search(r"timezone|utc|iso.?8601|epoch|format|offset", window):
                findings.append(Finding("S", "S.TIMESTAMP", i + 1,
                    "Timestamp handling mentioned without timezone/format/precision "
                    "detail — confirm the source's time format and TZ."))
    return findings


def check_foundry_function_limits(text):
    """F.WRONGLIMIT — stale/flat function-limit claims."""
    findings = []
    for i, line in enumerate(_lines(text)):
        low = line.lower()
        if re.search(r"15[\s-]*min", low) and re.search(r"function|timeout|foundry|faas", low):
            findings.append(Finding("F", "F.WRONGLIMIT", i + 1,
                "Cites a flat 15-minute function limit. Real: timeout 30s default / "
                "900s max; payloads <=124 KB request / <=120 KB response."))
    return findings


def check_mechanism_scope(text):
    """S.SCOPEMATCH / E.MECHMISMATCH — ingest mechanism vs declared scope."""
    findings = []
    low = text.lower()
    uses_lookup = bool(re.search(r"upload_file|lookup[\s_-]?file|ngsiem\(\)", low))
    uses_event = bool(re.search(r"foundrylogscale|ingest_data|ingestdatav1", low))
    has_applogs = "app-logs" in low
    has_humio = "humio-auth-proxy" in low
    if uses_lookup and not has_humio:
        findings.append(Finding("S", "S.SCOPEMATCH", 0,
            "Lookup-file upload (NGSIEM().upload_file) requires scope "
            "'humio-auth-proxy:write' — not found in the runbook."))
    if uses_event and not has_applogs:
        findings.append(Finding("S", "S.SCOPEMATCH", 0,
            "LogScale event ingest (FoundryLogScale/IngestDataV1) requires scope "
            "'app-logs:write' — not found in the runbook."))
    return findings


def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "usage: lint.py <runbook.md>"}))
        sys.exit(0)

    path = Path(sys.argv[1])
    if not path.exists():
        print(json.dumps({"error": f"file not found: {path}"}))
        sys.exit(0)

    text = path.read_text(errors="ignore")

    findings = []
    findings += check_required_sections(text)
    findings += check_uncited_concrete_claims(text)
    fab, urls = check_citation_shape(text)
    findings += fab
    findings += check_normalization(text)
    findings += check_foundry_function_limits(text)
    findings += check_mechanism_scope(text)

    buckets = {
        "errors": "E",
        "source_authenticity": "C",
        "semantic_normalization": "S",
        "version_ui": "F",
        "house_style": "H",
        "risks": "R",
    }
    output = {name: [{"code": f.code, "line": f.line, "message": f.message}
                     for f in findings if f.severity == sev]
              for name, sev in buckets.items()}
    output["_summary"] = {
        "total_findings": len(findings),
        "urls_cited": len(urls),
        "note": "Heuristic only. A clean run does NOT prove sourcing is genuine — "
                "the blind critic and human reviewer verify that citations support "
                "their claims.",
    }
    print(json.dumps(output, indent=2))
    sys.exit(0)


if __name__ == "__main__":
    main()
