#!/usr/bin/env python3
"""envdiff: Zero-dependency CLI to diff .env vs .env.example and flag weak config secrets."""
import argparse
import sys

WEAK = {"1234", "123456", "password", "admin", "secret", "changeme", "test", "dev"}

def parse_env(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        if line.startswith("export "):
            line = line[7:].strip()
        k, v = line.split("=", 1)
        out[k.strip()] = v.strip().strip("'\"")
    return out

def audit_env(env_text: str, example_text: str = "") -> list[str]:
    env_map = parse_env(env_text)
    ex_map = parse_env(example_text)
    issues: list[str] = []
    for k, v in env_map.items():
        if k.upper() in {"DEBUG", "APP_DEBUG"} and v.lower() in {"true", "1", "yes"}:
            issues.append(f"[CRIT] {k}: Debug mode enabled")
        if any(w in k.upper() for w in ("SECRET", "TOKEN", "KEY", "PASS")) and (v.lower() in WEAK or len(v) < 12):
            issues.append(f"[CRIT] {k}: Weak or short secret")
    for k in ex_map:
        if k not in env_map:
            issues.append(f"[WARN] {k}: Missing from .env")
    return issues

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Audit .env secrets and diff against .env.example")
    p.add_argument("env_file", help="Path to .env file")
    p.add_argument("--example", help="Path to .env.example file", default="")
    args = p.parse_args(argv)
    env_txt = open(args.env_file, "r", encoding="utf-8", errors="replace").read()
    ex_txt = open(args.example, "r", encoding="utf-8", errors="replace").read() if args.example else ""
    issues = audit_env(env_txt, ex_txt)
    for item in issues:
        print(item)
    return 1 if any(i.startswith("[CRIT]") for i in issues) else 0

if __name__ == "__main__":
    raise SystemExit(main())
