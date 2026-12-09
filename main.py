#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook — make.fun bounty entry.

A program that writes one fixed playbook text to /output/entry.txt: how a
solo developer with $0 upfront capital and an AI coding assistant earns a
first $500 in 72 hours, paid on completion. Five jobs of $100, each naming
the platform, the buyer and their pain, the deliverable, the price, and the
exact outreach message, on hour windows that run 0 to 72 without gaps.

The text is a fixed string: it does not change between runs, so the output
is byte-identical every time. No network, no clock, no random, no paths.
"""

import os
import sys

# The playbook. 972 characters, 7 lines, no trailing newline: the gate
# counts the file's characters, so the file holds exactly this text.
PLAYBOOK = (
    "$0 TO $500 IN 72 HOURS. No capital, no followers, no paid tools. Paid on delivery.\n"
    "1. H0-14 Cold email Shopify stores: mobile checkout errors. Fix checkout, $100. "
    'Say: "Your mobile checkout errors - I fix it today, $100 on delivery."\n'
    "2. H14-28 X DM course creators: sales page gets clicks, no sales. New sales page, $100. "
    'Say: "Your page gets clicks, no sales - I rebuild it, $100 on delivery."\n'
    "3. H28-42 LinkedIn SaaS founders: half of signups quit onboarding. Onboarding checklist page, $100. "
    'Say: "Half your signups quit onboarding - I ship a checklist that keeps them, $100 on delivery."\n'
    "4. H42-56 Reddit r/forhire: indie hacker, landing page converts 0%. Rebuild + waitlist, $100. "
    'Say: "Your page gets traffic, no signups - I rebuild it, $100 on delivery."\n'
    "5. H56-72 Instagram DM local gyms: bookings by phone only. Booking page + Stripe, $100. "
    'Say: "You lose bookings to phone tag - I add online booking, $100 on delivery."\n'
    "5 jobs x $100 = $500, all paid by hour 72."
)


def check_gate(text):
    """The gate: /output/entry.txt must be UTF-8 text of 1 to 1000
    characters, not only whitespace. Fail loudly instead of silently
    producing an invalid entry."""
    if not 1 <= len(text) <= 1000 or not text.strip():
        sys.exit(f"playbook fails the entry gate: {len(text)} characters")
    text.encode("utf-8")


def output_path():
    """The entrypoint contract: the program writes its text to
    /output/entry.txt. MAKEFUN_OUTPUT_DIR overrides the directory for
    local runs only; the grader runs with the default, /output."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    check_gate(PLAYBOOK)
    path = output_path()
    write_entry(path, PLAYBOOK)
    print(f"wrote {path}: {len(PLAYBOOK)} characters")


if __name__ == "__main__":
    main()
