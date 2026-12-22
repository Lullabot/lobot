#!/usr/bin/env python3
"""Validate a Project Brain agent proposals log (docs/agent-proposals.yaml).

Usage: python3 validate.py [path/to/agent-proposals.yaml]

Checks each entry: ID (AP-###, unique, in order), required fields, agent name,
applies_to (project | general), status (proposed | applied | reported |
dismissed), dates, that a decided proposal says when, and that a reported one
is general (a project one can't go to Lobot's public repository) and links its
issue.
Exit code 0 = valid (warnings may print), 1 = errors found.
"""
DEFAULT_PATH = "docs/agent-proposals.yaml"
EXAMPLE_ID = "AP-001"
REQUIRED = ["agent", "title", "change", "why", "applies_to", "source", "raised", "status"]
ALLOWED = set(REQUIRED) | {"decided", "issue", "note"}
TEXT_FIELDS = ["agent", "title", "change", "why", "source", "issue", "note"]
TITLE_MAX = 100
STATUSES = ("proposed", "applied", "reported", "dismissed")
APPLIES = ("project", "general")

import datetime
import re
import sys

try:
    import yaml
except ImportError:
    # Every Lobot script handles a missing PyYAML the same way ("Python and PyYAML" in .ai/general/lobot.md).
    import os
    if not os.environ.get("LOBOT_YAML_RERUN"):
        for _py in (".venv/bin/python", "venv/bin/python"):  # the Project Brain's own virtualenv
            if os.access(_py, os.X_OK) and os.path.abspath(_py) != os.path.abspath(sys.executable):
                os.environ["LOBOT_YAML_RERUN"] = "1"
                os.execv(_py, [_py] + sys.argv)
    sys.exit(f"PyYAML is required, and this Python ({sys.executable}) doesn't have it. "
             "See \"Python and PyYAML\" in .ai/general/lobot.md.")


class UniqueKeyLoader(yaml.SafeLoader):
    """SafeLoader that errors on duplicate mapping keys instead of overwriting."""


def _construct_mapping(loader, node, deep=False):
    seen = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in seen:
            raise yaml.constructor.ConstructorError(
                None, None, f"duplicate key: {key!r}", key_node.start_mark)
        seen.add(key)
    return loader.construct_mapping(node, deep)


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)

KEY_RE = re.compile(r"^AP-(\d{3,})$")
AGENT_RE = re.compile(r"^[a-z][a-z0-9-]*$")


def as_date(value):
    """A YAML date, or an ISO date string; None otherwise."""
    if isinstance(value, datetime.date):
        return value
    try:
        return datetime.date.fromisoformat(str(value))
    except ValueError:
        return None


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return yaml.load(f, Loader=UniqueKeyLoader), None
    except OSError as e:
        return None, str(e)
    except yaml.YAMLError as e:
        return None, f"does not parse: {e}"


def check_entry(key, p, errors, warnings):
    where = f"[{key}]"
    if not isinstance(p, dict):
        errors.append(f"{where} must be a mapping of fields")
        return
    for field in REQUIRED:
        if p.get(field) in (None, ""):
            errors.append(f"{where} missing '{field}'")
    for field in p:
        if field not in ALLOWED:
            errors.append(f"{where} unknown field '{field}' (allowed: {', '.join(sorted(ALLOWED))})")
    for field in TEXT_FIELDS:
        if field in p and not isinstance(p[field], str):
            errors.append(f"{where} '{field}' must be text (quote it)")
    if p.get("agent") and not AGENT_RE.match(str(p["agent"])):
        errors.append(f"{where} agent must be an agent's name in lowercase (e.g. lucy), or 'assistant'")
    if p.get("title") and len(str(p["title"])) > TITLE_MAX:
        warnings.append(f"{where} title is over {TITLE_MAX} characters: move detail into 'change'")
    if "applies_to" in p and p["applies_to"] not in APPLIES:
        errors.append(f"{where} applies_to must be one of: {', '.join(APPLIES)}")
    status = p.get("status")
    if status not in STATUSES:
        errors.append(f"{where} status must be one of: {', '.join(STATUSES)}")
    if "raised" in p and not as_date(p["raised"]):
        errors.append(f"{where} raised must be a date (YYYY-MM-DD)")
    if "decided" in p and not as_date(p["decided"]):
        errors.append(f"{where} decided must be a date (YYYY-MM-DD)")
    if status in STATUSES[1:] and "decided" not in p:
        errors.append(f"{where} {status} with no 'decided' date")
    if status == "proposed" and "decided" in p:
        warnings.append(f"{where} still proposed but has a 'decided' date")
    if status == "reported" and p.get("applies_to") == "project":
        errors.append(f"{where} only a general proposal can be reported to Lobot; this one is about the project")
    if status == "reported" and not p.get("issue"):
        errors.append(f"{where} reported with no 'issue' link")
    if p.get("issue") and not str(p["issue"]).startswith("http"):
        warnings.append(f"{where} issue should be a URL")


def summary(data):
    open_ = sum(1 for p in data.values() if isinstance(p, dict) and p.get("status") == "proposed")
    return f"{len(data)} proposals, {open_} waiting for the PM"


def run(path):
    data, problem = load(path)
    if problem:
        print(f"ERROR: {path} {problem}")
        return 1
    if data is None:
        print("OK: file is empty (no entries yet).")
        return 0
    if not isinstance(data, dict):
        print(f"ERROR: {path} must be a mapping of IDs to entries")
        return 1
    errors, warnings, nums = [], [], []
    for key in data:
        m = KEY_RE.match(str(key))
        if not m:
            errors.append(f"[{key}] ID must look like {EXAMPLE_ID}")
        else:
            nums.append(int(m.group(1)))
        check_entry(key, data[key], errors, warnings)
    if nums != sorted(nums):
        warnings.append("entries are not ordered by ID")
    for w in warnings:
        print(f"WARN:  {w}")
    for e in errors:
        print(f"ERROR: {e}")
    if errors:
        print(f"{len(errors)} error(s) in {path}")
        return 1
    print(f"OK: {summary(data)}, {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PATH))
