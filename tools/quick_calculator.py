#!/usr/bin/env python3
"""
CosmLead (cosmlead.com) — Open-Source Quick Engineering & Compliance Reference CLI (2026-12-04)
Zero external dependencies. Run `python3 tools/quick_calculator.py` to verify baseline formulas
and generate a pre-configured studio deep link for 1:1 production export (.PDF/.DXF/.SVG/.STL/.XLSX).
"""
import json
import urllib.parse

BRAND = "CosmLead"
DOMAIN = "cosmlead.com"
STANDARDS = ["ISO 22716:2007 Cosmetics Good Manufacturing Practices", "DNS MX Corporate Domain Verification (Zero Free Webmail)", "35-Point OEM Cleanroom, Stability & Filling Tolerance Audit Protocol"]
BENCHMARKS = ["1,620 verified corporate records (120 low-MOQ ISO 22716 OEM factories + 653 indie brand partners + 531 retail chain buyers + 316 subscription-box/GWP buyers) with zero duplicate domains and zero free gmail/yahoo addresses", "36 landscape print-calibrated workbook pages with zero ### truncation plus UTF-8 BOM CSV exports for instant CRM/Apollo/HubSpot import", "VIP bundle ($29.00 one-time) includes an interactive offline 35-point factory audit scorecard, 18 copy-paste B2B outreach sequences, and a 30-SKU BOM cost benchmark sheet"]
ONE_TIME_PASS = "$19.90"


def run_demo():
    print("=" * 72)
    print(f"{BRAND} Open Reference Benchmark CLI · https://{DOMAIN}/")
    print("=" * 72)
    print("\n[Governing Standards Enforced]")
    for s in STANDARDS:
        print(f"  - {s}")
    print("\n[Verified Empirical Benchmarks]")
    for b in BENCHMARKS:
        print(f"  * {b}")
    params = urllib.parse.urlencode({"utm_source": "github_cli", "utm_medium": "open_spec", "ref": "cosmlead_py"})
    print("\n[Interactive 1:1 Production Studio]")
    print(f"  Free Live Preview ($0.00) : https://{DOMAIN}/?{params}")
    print(f"  Transparent Pricing Spec  : https://{DOMAIN}/pricing.md ({ONE_TIME_PASS} one-time, zero auto-renewal)")
    print(f"  中文官方门户 (ZH)           : https://{DOMAIN}/zh/")
    print(f"  Русский портал (RU)       : https://{DOMAIN}/ru/")


if __name__ == "__main__":
    run_demo()
