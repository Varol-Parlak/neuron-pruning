"""Pre-specified main-suite refinements after inspecting the pilot."""
import json
import re

from score import score


def unbox(text):
    fence = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", text.strip(), re.I | re.S)
    return fence[1] if fence else text.strip()


def invalid_constant(name):
    raise ValueError(name)


def main_score(x, answer, truncated):
    out = score(x, answer, truncated)
    if x.get("subset") == "ifeval":
        checks = out["constraints"]
        key = "detectable_format:json_format"
        if key in checks:
            data = unbox(answer) if x["id"] in ("if-1148", "if-2404") else answer
            try:
                json.loads(data, parse_constant=invalid_constant)
                checks[key] = True
            except ValueError:
                checks[key] = False
        if x["id"] == "if-1551":
            checks["detectable_format:title"] = len(re.findall(r"<<[^<>\n]+>>", answer)) >= 2
        out["strict"] = bool(answer.strip()) and not truncated and all(checks.values())
    elif x.get("subset") == "custom":
        # Parse a standalone answer even when Markdown, case or a prefix breaks the required format.
        text = unbox(answer)
        last = re.sub(r"(?i)^answer\s*:\s*", "", text.split("\n")[-1].strip())
        if x["kind"] == "json":
            out["correct"] = score(x, text, truncated)["correct"]
        elif x["kind"] == "list":
            out["correct"] = score(x, last.removeprefix("[").removesuffix("]"), truncated)["correct"]
        else:
            out["correct"] = not truncated and last.strip("[] .").lower() == str(x["gold"])
        out["joint"] = out["strict"] and out["correct"]
    return out
