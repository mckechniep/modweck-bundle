#!/usr/bin/env python3
"""Audit frontend briefs and source files for generic-design risk.

Layered checks:
  - Slop language detection (sleek, premium, gradient, centered hero, ...)
  - Required-concept coverage (art direction, states, a11y, responsive, ...)
  - Code-level slop signals (default Tailwind palette density, repeated
    identical grids, centered-alignment overuse, Lucide-only icons)
  - Exit code reflects combined severity, not just hard failures.
"""
from __future__ import annotations

import argparse
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


SUPPORTED_SUFFIXES = {
    ".md", ".txt", ".html", ".css", ".scss",
    ".tsx", ".jsx", ".ts", ".js", ".vue", ".svelte",
}

PROSE_SUFFIXES = {".md", ".txt"}
CODE_SUFFIXES = {".tsx", ".jsx", ".html", ".vue", ".svelte"}
STYLE_SUFFIXES = {".css", ".scss"}


SLOP_PATTERNS = {
    "weak_direction": [
        r"\bclean modern\b", r"\bmodern clean\b", r"\bsleek\b",
        r"\bpremium\b", r"\bprofessional\b", r"\bbeautifully designed\b",
        r"\bcutting[- ]edge\b", r"\bnext[- ]gen\b",
    ],
    "generic_visuals": [
        r"\bpurple[- ]to[- ]blue gradient\b", r"\bgradient blob\b",
        r"\bfloating (3d )?shape", r"\bglassmorphism\b",
        r"\bstock (photo|image)", r"\babstract sphere\b",
    ],
    "template_layout": [
        r"\btwo ctas?\b", r"\bthree cards\b", r"\bcard grid\b",
        r"\bcentered hero\b", r"\bfeature cards\b", r"\bbento grid\b(?! with)",
    ],
}

REQUIRED_CONCEPTS = {
    "art direction": [r"art direction", r"visual personality", r"motif"],
    "ux spine":      [r"user goal", r"primary path", r"scan order", r"hierarchy"],
    "states":        [r"hover", r"focus", r"loading", r"error", r"empty", r"disabled"],
    "accessibility": [r"accessibility", r"keyboard", r"contrast", r"focus[- ]visible"],
    "responsive":    [r"responsive", r"mobile", r"desktop", r"breakpoint"],
    "implementation":[r"\btoken\b", r"\bcomponent\b", r"\bhandoff\b", r"\bqa\b"],
}

# Code-level slop signals. Each entry: (key, regex, threshold, severity, message)
CODE_SIGNALS = [
    ("default_tailwind_palette",
     re.compile(r"\b(bg|text|border|ring|from|to|via)-(slate|gray|zinc|neutral|stone)-\d{2,3}\b"),
     12, "warn",
     "Default Tailwind grayscale palette used heavily — art direction is doing no color work."),
    ("centered_alignment_overuse",
     re.compile(r"\b(text-center|items-center|justify-center|mx-auto)\b"),
     20, "warn",
     "Centered alignment dominates — likely centered-everything template layout."),
    ("uniform_card_grid",
     re.compile(r"\bgrid[- ]cols[- ]3\b|\bgrid-template-columns:\s*repeat\(3,\s*1fr\)"),
     2, "warn",
     "Repeated 3-up grids appear — uniform card walls are a strong template signal."),
    ("lucide_icon_monoculture",
     re.compile(r"from\s+['\"]lucide-react['\"]"),
     4, "warn",
     "Lucide-only iconography — generic outline icons read as default."),
    ("placeholder_copy",
     re.compile(r"\b(lorem ipsum|placeholder text|your headline here|tagline goes here)\b", re.I),
     1, "fail",
     "Placeholder copy survived into source — ship blocker."),
    ("hardcoded_hex_density",
     re.compile(r"#[0-9a-fA-F]{6}\b"),
     20, "warn",
     "Many hardcoded hex colors — palette is not tokenized."),
    ("inline_style_overuse",
     re.compile(r"style=\{?[\"']"),
     15, "warn",
     "Inline styles used heavily — design tokens / class system is being bypassed."),
]


@dataclass
class Finding:
    severity: str  # "fail" | "warn" | "info"
    title: str
    detail: str


def supported_file(path: Path) -> bool:
    return path.is_file() and path.suffix.lower() in SUPPORTED_SUFFIXES


def iter_files(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if supported_file(path):
            files.append(path)
        elif path.is_dir():
            files.extend(filter(supported_file, path.rglob("*")))
    return sorted(files)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def clean_pattern(pattern: str) -> str:
    return pattern.replace(r"\b", "").replace("\\", "")


def find_slop(label: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    lowered = text.lower()
    for group, patterns in SLOP_PATTERNS.items():
        hits = [clean_pattern(p) for p in patterns if re.search(p, lowered)]
        if hits:
            findings.append(Finding(
                "warn",
                f"{label}: {group.replace('_', ' ')} language appears",
                "Matched: " + ", ".join(sorted(set(hits))),
            ))
    return findings


def find_missing_concepts(text: str) -> list[Finding]:
    lowered = text.lower()
    findings: list[Finding] = []
    for concept, patterns in REQUIRED_CONCEPTS.items():
        if not any(re.search(p, lowered) for p in patterns):
            findings.append(Finding(
                "fail",
                f"brief: missing {concept}",
                "Add explicit production guidance for this area.",
            ))
    return findings


def find_code_signals(label: str, text: str, suffix: str) -> list[Finding]:
    if suffix not in CODE_SUFFIXES and suffix not in STYLE_SUFFIXES:
        return []
    findings: list[Finding] = []
    for key, pattern, threshold, severity, message in CODE_SIGNALS:
        matches = pattern.findall(text)
        count = len(matches)
        if count >= threshold:
            findings.append(Finding(
                severity,
                f"{label}: {key.replace('_', ' ')} ({count} hits)",
                message,
            ))
    return findings


def severity_score(findings: list[Finding]) -> int:
    """Combined severity. fail = 3, warn = 1, info = 0."""
    weights = {"fail": 3, "warn": 1, "info": 0}
    return sum(weights.get(f.severity, 0) for f in findings)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit frontend briefs and source files for generic-design risk."
    )
    parser.add_argument("paths", nargs="+", type=Path, help="Files/directories to audit")
    parser.add_argument("--fail-threshold", type=int, default=3,
                        help="Exit non-zero when severity score >= threshold (default: 3)")
    parser.add_argument("--no-concepts", action="store_true",
                        help="Skip required-concept coverage check (use for code-only audits)")
    args = parser.parse_args()

    files = iter_files(args.paths)
    if not files:
        print("# Frontend Design Audit\n\nNo supported files found.")
        return 1

    all_findings: list[Finding] = []
    prose_text: list[str] = []

    for file_path in files:
        text = read_text(file_path)
        suffix = file_path.suffix.lower()

        all_findings.extend(find_slop(str(file_path), text))
        all_findings.extend(find_code_signals(str(file_path), text, suffix))

        if suffix in PROSE_SUFFIXES:
            prose_text.append(text)

    if not args.no_concepts and prose_text:
        all_findings.extend(find_missing_concepts("\n".join(prose_text)))

    counts = Counter(f.severity for f in all_findings)
    score = severity_score(all_findings)

    print("# Frontend Design Audit")
    print()
    print(f"Files scanned:    {len(files)}")
    print(f"Failures:         {counts['fail']}")
    print(f"Warnings:         {counts['warn']}")
    print(f"Severity score:   {score} (threshold: {args.fail_threshold})")
    print()

    print("## Findings")
    if not all_findings:
        print("\nNo issues found.\n")
    else:
        print()
        for finding in sorted(all_findings, key=lambda f: (-{"fail": 2, "warn": 1, "info": 0}[f.severity], f.title)):
            print(f"- [{finding.severity.upper()}] {finding.title}")
            print(f"  - {finding.detail}")

    return int(score >= args.fail_threshold)


if __name__ == "__main__":
    raise SystemExit(main())
