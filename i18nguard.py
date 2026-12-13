#!/usr/bin/env python3
"""Check placeholders in two JSON resources. Micky."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def bad_constant(x):
    raise ValueError(f"invalid JSON number {x}")


def read_json(path):
    try:
        value = json.loads(Path(path).read_text(encoding="utf-8-sig"),
                           object_pairs_hook=unique, parse_constant=bad_constant)
        # Reject unpaired surrogates, NaN and overflow to Infinity.
        json.dumps(value, ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (ValueError, RecursionError) as exc:
        raise ValueError(f"{path}: {exc}") from exc
    if not isinstance(value, (list, dict)):
        raise ValueError(f"{path}: expected an object or array at the root")
    return value


def child(pointer, name):
    return pointer + "/" + str(name).replace("~", "~0").replace("/", "~1")


def index(tree):
    leaves, nodes = {}, {}

    def walk(x, p):
        if isinstance(x, (dict, list)):
            nodes[p] = type(x).__name__
            for k, v in (x.items() if isinstance(x, dict) else enumerate(x)):
                walk(v, child(p, k))
        else:
            leaves[p] = x
    walk(tree, "")
    return leaves, nodes


# Format-specific tokens are compared as multisets except for sequential printf.
TOKEN = re.compile(
    r"\{\{\s*-?\s*[\w.$-]+(?:\s*,[^{}]+)?\s*\}\}"
    r"|\$?\{\s*[\w.$-]+(?:\s*[:,][^{}]+)?\s*\}"
    r"|%\{[\w.]+\}|%%"
    r"|%(?:\d+\$|\([\w.]+\))?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?(?:ll|hh|[lhz])?[diuoxXfFeEgGcs@]"
)


def placeholders(s):
    items, ordered = Counter(), []
    for tok in TOKEN.findall(s):
        if tok.startswith("%") and tok != "%%" and not re.match(r"%(?:\d+\$|\(|\{)", tok):
            ordered.append(tok)
        else:
            key = tok
            if tok.startswith("{{"):
                key = "{{" + tok[2:-2].strip() + "}}"
            items[key] += 1
    return items, ordered


def delta(a, b):
    return {"missing": sorted((a-b).elements()), "added": sorted((b-a).elements())}


def check(source, translation):
    ref, ref_types = index(source)
    dst, dst_types = index(translation)
    issues = []
    for path in sorted(set(ref) | set(dst) | set(ref_types) | set(dst_types)):
        where = path or "(root)"
        if path not in dst and path not in dst_types:
            issues.append(f"{where}  missing key")
        elif path not in ref and path not in ref_types:
            issues.append(f"{where}  extra key")
        elif path in ref_types or path in dst_types:
            if ref_types.get(path) != dst_types.get(path):
                issues.append(f"{where}  structure changed")
        elif type(ref[path]) is not type(dst[path]):
            if not ({type(ref[path]), type(dst[path])} <= {int, float}):
                issues.append(f"{where}  type changed")
        elif isinstance(ref[path], str):
            left, seq = placeholders(ref[path])
            right, other = placeholders(dst[path])
            for kind, tokens in delta(left, right).items():
                if tokens:
                    issues.append(f"{where}  {kind} " + " ".join(tokens))
            if seq != other:
                issues.append(f"{where}  printf {seq} -> {other}")
    return issues


def run():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("translation", type=Path)
    args = cli.parse_args()
    try:
        issues = check(read_json(args.source), read_json(args.translation))
        out = "\n".join(issues) if issues else "OK · placeholders match"
        sys.stdout.buffer.write((out + "\n").encode("utf-8"))
        return int(bool(issues))
    except (OSError, ValueError, RecursionError) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    sys.exit(run())
