"""Print a 72-hour, zero-capital playbook for a first $500.

The mechanism is a demo-first quote calculator for fence and deck
contractors: the assistant builds one template, personalizes it for
twenty named prospects before first contact, and the outreach message
links to finished work instead of a pitch. Two owners paying $250 on
delivery is the whole $500, collected on a same-day rail, with a second
batch of demos as the allowance for refusals.
"""

import os
from pathlib import Path

PLAN = (
    "H1 (0-8h): With your AI assistant build one fence-quote calculator "
    "(HTML/JS): feet x material price + gate = instant estimate, lead form "
    "to owner's email. Host free on Netlify. On Google Maps list 40 "
    "fence/deck contractors, 4.5+ stars, no quote tool on their site: "
    "after-hours shoppers never call. Assistant clones the demo for the "
    "best 20, swapping logo, city and per-foot prices from each site.\n"
    "H2 (8-40h): Instagram DM or site email each owner: 'Built you a quote "
    "page: [link]. Homeowners price a fence at 9pm; you get name, phone, "
    "footage by email. Want it on your site? $250 flat, live today, pay "
    "on delivery.' Follow up at 40h with a screenshot of a test lead.\n"
    "H3 (40-72h): Embed for the 2 yeses (one iframe snippet; assistant "
    "wires free Formspree to their email; send a test lead together). "
    "Collect $250 each by Zelle/Venmo: 2 x $250 = $500, $0 spent. Only 1 "
    "yes by 48h? Assistant personalizes 30 more demos for deck builders "
    "in the next city; same DM, template unchanged."
)


def emit() -> str:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(PLAN, encoding="utf-8")
    except OSError:
        pass  # stdout below still carries the playbook
    return PLAN


if __name__ == "__main__":
    print(emit())
