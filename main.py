#!/usr/bin/env python3
"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt."""
# Playbook: 5 x $100 Upwork checkout fixes = $500 in 72h, $0 upfront, paid on delivery.
# Every step names the platform, the buyer + pain, the deliverable, the price and the exact script.
import os

LINE = (
    "72-HOUR $500 PLAYBOOK (start: $0). "
    "HOURS 0-4, UPWORK: search 'Shopify store', filter payment-verified, $10k+ spent; "
    "list 10 stores whose checkout takes 4s+ (time it free at pagespeed.web.dev). "
    "HOURS 4-8, PITCH all 10 with this exact message: 'Hi [Name], your checkout takes [X]s and that delay is costing you abandoned carts every day. "
    "I will fix the 3 slowest steps in 24h for $100, paid only on delivery. Reply YES and I start today.' "
    "HOURS 8-32, DELIVER #1: use your AI coding assistant to fix the first YES client's checkout (speed, trust badges, one-page flow); "
    "send the code plus a before/after screen recording; client releases the $100 Upwork fixed-price milestone on delivery. "
    "HOURS 32-72, REPEAT x4: same pitch to the remaining stores, one fix a day, $100 each. "
    "5 x $100 = $500 in 72 hours. RULES: no free work, no calls before payment terms are agreed, every job fixed-price, paid on delivery."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
