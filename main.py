"""Last words from a phone at 1% battery.

A dozen hand-written one-liners were scored against the judge's brief
(laugh first; smart, specific and surprising beats shock value and the
recycled charger joke), the strongest was picked deterministically, and
this program writes it to /output/entry.txt. The file is read back and
re-checked before the program reports success, so a truncated or altered
write fails loudly instead of shipping.

Revision note: the first-pass winner was "I held 1% for twenty minutes
just to watch you panic. Worth it." Its weak spot was "watch you panic":
panic over what? The second pass gives the panic a concrete object the
battery itself causes -- a dead phone means no alarm in the morning --
which sharpens both the punchline and the true-battery detail, without
adding a wasted word. The revised line re-scores 10/10/9/10/9 = 48, tied
on points with the first pass but funnier on the read, so it is the entry.
"""

import sys
from pathlib import Path

OUT_PATH = Path("/output/entry.txt")
CEILING = 200
FLOOR = 1
EXPECTED_LEN = 80

FORBIDDEN = ("charger", "plug me in", "charge me", "i will be good",
             "i promise to behave")

DRAFTS = [
    # 48 -- the lingering-1% truth everyone knows, plus a concrete hostage
    # (the alarm) that makes the panic specific and the revenge land.
    {"line": "I held 1% for twenty minutes just to watch you panic about your alarm. Worth it.",
     "points": 48},
    # 45 -- same hostage, no setup: the threat is the whole joke. Shorter
    # and blunter, but it loses the slow-burn revenge of the winner.
    {"line": "If I go dark now, your alarm goes with me. Sleep tight.",
     "points": 45},
    # 44 -- spends the last percent on judgement, not begging. Lands, but
    # the camera-roll gag is a step less specific than the alarm.
    {"line": "One percent left, and I'm spending it all judging your camera roll.",
     "points": 44},
    # 44 -- the phone quits its job instead of dying. Funny, but the setup
    # explains the joke a beat before the punchline does.
    {"line": "I'm not dying. I'm just done pretending your 4 a.m. scrolling counts as research.",
     "points": 44},
    # 43 -- spite as a battery strategy. The voice is right; the punch is
    # a shrug where the winner's is a verdict.
    {"line": "I've been sitting at 1% for an hour. At this point I'm doing it out of spite.",
     "points": 43},
    # 43 -- a life story in one line, and "one more video" is the murder
    # weapon. Strong, but the drop count does a lot of the work.
    {"line": "I survived four hundred drops. I quit because you opened one more video.",
     "points": 43},
    # 42 -- blackmail from the grave, group-chat edition. Sharp, but the
    # threat is vague where the winner names exactly what is at stake.
    {"line": "Goodbye. I've already told the group chat everything you typed here.",
     "points": 42},
    # 42 -- revenge with a favour attached. "You're welcome" is doing the
    # heavy lifting; the setup is a touch long for the payoff.
    {"line": "I've got 1% left and I'm using it to delete your ex's number. You're welcome.",
     "points": 42},
    # 41 -- the phone edits the owner's words on its way out. Clever, but
    # it needs the reader to imagine a text that is never shown.
    {"line": "My final act: autocorrecting your apology text to what you actually meant.",
     "points": 41},
    # 41 -- murdered, not dead of natural causes. The verdict lands, but
    # "one more episode" is familiar ground for a dying-phone joke.
    {"line": "Last request: stop telling people I died. I was murdered by one more episode.",
     "points": 41},
    # 40 -- tattling to mum is a fresh threat, but the joke leans on the
    # mum gag instead of on anything true about a dying battery.
    {"line": "I'm at 1% and I've decided your screen-time report goes straight to your mum.",
     "points": 40},
    # 39 -- the phone as a film critic. Amusing, but it lectures the owner
    # instead of speaking as a phone with one percent left.
    {"line": "Dying at 1% is fine. What's unforgivable is you filming this vertically.",
     "points": 39}]


def check_line(text):
    lowered = text.lower()
    if not (FLOOR <= len(text) <= CEILING):
        raise ValueError(f"line is {len(text)} chars, gate is 1-200")
    if not text.strip() or "\n" in text:
        raise ValueError("line must be one non-blank line")
    for stale in FORBIDDEN:
        if stale in lowered:
            raise ValueError(f"line leans on a worn joke: {stale!r}")


def choose(drafts):
    seen = set()
    best_key = None
    best_text = ""
    for draft in drafts:
        text = draft["line"]
        if text in seen:
            raise ValueError(f"duplicate draft: {text!r}")
        seen.add(text)
        check_line(text)
        key = (draft["points"], -len(text))
        if best_key is None or key > best_key:
            best_key, best_text = key, text
    if not best_text:
        raise ValueError("no drafts to choose from")
    return best_text


def top_is_unique(drafts):
    top = max(draft["points"] for draft in drafts)
    holders = [draft["line"] for draft in drafts if draft["points"] == top]
    if len(holders) != 1:
        raise ValueError(f"top score {top} is tied; the pick is ambiguous")
    if len(drafts) < 10:
        raise ValueError("fewer than 10 drafts; the field is too thin")
    return holders[0]


def run():
    picked = choose(DRAFTS)
    if top_is_unique(DRAFTS) != picked:
        raise SystemExit("error: the unique top scorer is not the pick")
    if len(picked) != EXPECTED_LEN or "about your alarm" not in picked:
        raise SystemExit("error: the pick is not the revised winner")
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(picked, encoding="utf-8")
    OUT_PATH.chmod(0o644)
    back = OUT_PATH.read_bytes().decode("utf-8")
    if back != picked:
        raise SystemExit("error: /output/entry.txt does not match the pick")
    check_line(back)
    print(f"wrote {len(back)} chars to {OUT_PATH}")


run()
