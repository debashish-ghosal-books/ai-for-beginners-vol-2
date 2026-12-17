#!/usr/bin/env python3
"""Fill the templates with made-up notes, run them in Claude Code, and check the replies.

Needs Python 3.9 or later and the `claude` command, already signed in. This script holds no
keys and reads none. See harness/README.md.

    python3 harness/run.py --dry-run          build the prompts, call nothing
    python3 harness/run.py                    run every case once on Haiku
    python3 harness/run.py --only recap       run the cases whose id contains "recap"
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATES = HERE.parent / "templates"
RESULTS = HERE / "results"  # listed in .gitignore

SYSTEM = "You are a helpful AI chat assistant."
# Claude Code can tell the model your account email, so mask any address in a reply.
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")
# Placeholders that are meant to stay in a prompt.
KEEP = ("Needs confirmation", "My example here", "Person A", "Person B", "Client A")


def block(file, heading, index):
    """The index-th code block under '## heading' in templates/<file>."""
    text = (TEMPLATES / file).read_text(encoding="utf-8")
    sections = re.split(r"^## (.+)$", text, flags=re.M)
    found = []
    for title, body in zip(sections[1::2], sections[2::2]):
        if title.strip() == heading:
            found += re.findall(r"^```text\n(.*?)\n```$", body, re.M | re.S)
    if index >= len(found):
        raise ValueError(f"no block {index} under '{heading}' in {file}")
    return found[index]


def fill(text, fills):
    """Replace each [placeholder] that starts with the given words, in order."""
    for start, value in fills:
        match = re.search(r"\[" + re.escape(start) + r"[^\]]*\]", text)
        if not match:
            raise ValueError(f"no placeholder starting '[{start}'")
        text = text[: match.start()] + value + text[match.end():]
    return text


def built(part):
    """One template, filled. "part" picks a step when a block holds several."""
    text = block(part["file"], part["heading"], part.get("block", 0))
    if "part" in part:
        text = text.split("\n\n")[part["part"]]
    return fill(text, part.get("fills", []))


def prompt_for(case):
    text = built(case)
    if "lead" in case:
        text = built(case["lead"]) + "\n\n" + text
    text = case.get("before", "") + text + case.get("after", "")
    left = [p for p in re.findall(r"\[[^\]]+\]", text)
            if p[1:-1] not in KEEP and p not in case.get("allow", [])]
    if left:
        raise ValueError(f"unfilled placeholders: {left}")
    return text


def ask(prompt, model):
    """One fresh chat: no tools, no settings, no project files, nothing saved."""
    command = ["claude", "-p", "--model", model, "--system-prompt", SYSTEM, "--tools", "",
               "--safe-mode", "--strict-mcp-config", "--disable-slash-commands",
               "--setting-sources", "", "--no-session-persistence"]
    with tempfile.TemporaryDirectory() as empty:
        done = subprocess.run(command, input=prompt, capture_output=True, text=True,
                              cwd=empty, timeout=300)
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    return EMAIL.sub("[email]", done.stdout.strip())


def check(reply, case):
    """The checks a reply fails, as short strings."""
    failed = []
    for pattern in case.get("must", []):
        if not re.search(pattern, reply, re.I | re.S):
            failed.append(f"missing /{pattern}/")
    for pattern in case.get("must_not", []):
        if re.search(pattern, reply, re.I | re.S):
            failed.append(f"should not contain /{pattern}/")
    words = len(reply.split())
    if "max_words" in case and words > case["max_words"]:
        failed.append(f"{words} words, limit {case['max_words']}")
    if reply.count("?") < case.get("min_questions", 0):
        failed.append(f"fewer than {case['min_questions']} questions")
    return failed


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--model", default="haiku", help="model for claude -p (default: haiku)")
    parser.add_argument("--runs", type=int, default=1, help="times to run each case (default: 1)")
    parser.add_argument("--jobs", type=int, default=4, help="calls at the same time (default: 4)")
    parser.add_argument("--only", default="", help="only cases whose id contains this")
    parser.add_argument("--dry-run", action="store_true", help="build the prompts and stop")
    args = parser.parse_args()

    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    cases = [c for c in cases if args.only in c["id"]]
    if not cases:
        sys.exit("no case matches --only")
    RESULTS.mkdir(exist_ok=True)
    prompts = {}
    for case in cases:
        prompts[case["id"]] = prompt_for(case)
        (RESULTS / f"{case['id']}.prompt.txt").write_text(prompts[case["id"]] + "\n", encoding="utf-8")
    if args.dry_run:
        print(f"{len(cases)} prompts written to {RESULTS}")
        return 0
    if not shutil.which("claude"):
        sys.exit("the `claude` command was not found")

    def one(job):
        case, run = job
        try:
            reply = ask(prompts[case["id"]], args.model)
        except (RuntimeError, subprocess.TimeoutExpired) as error:
            return case["id"], run, [f"error: {error}"]
        (RESULTS / f"{case['id']}.{run}.txt").write_text(reply + "\n", encoding="utf-8")
        return case["id"], run, check(reply, case)

    jobs = [(case, run) for case in cases for run in range(1, args.runs + 1)]
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        outcomes = list(pool.map(one, jobs))

    bad = 0
    for case_id, run, failed in outcomes:
        bad += bool(failed)
        print(f"{'FAIL' if failed else 'pass'}  {case_id} (run {run})  {'; '.join(failed)}")
    print(f"\n{len(outcomes) - bad} of {len(outcomes)} runs passed. Replies are in {RESULTS}")
    print("Read the replies too: these checks catch only what they look for.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
