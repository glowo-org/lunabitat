"""Prompts for agents come from the approved texts of this folder, and the table that says what to open
before which job stays true. (After compactions, prompts had been written anew from memory; the owner, 2026-12-26.)

    python3 problems/briefs/tools/brief.py fill <approved.md>[,<approved.md>…] <out.md> [--add extra.md] [name=value …]
        writes a prompt: the approved texts word for word, {name} filled in, then what is added for this job
    python3 problems/briefs/tools/brief.py check <prompt.md>
        what the prompt changes, drops or adds against the approved texts it names; exit 1 when a line of them is missing
    python3 problems/briefs/tools/brief.py map
        exit 1 when a guide, prompt or tool is not named where one looks for it, or a named file is gone

Claude Code uses .claude/settings.json. Codex uses codex-start, before-compact and codex-guard in .codex/hooks.json.
    brief.py guard      before an agent starts or gets a message: refuses one whose prompt comes from no approved text,
                        and shows the owner what the prompt changes of it
    brief.py start      when a session starts, resumes or was compacted: the state of the table
"""
import contextlib, io, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
BRIEFS = ROOT / "problems/briefs"
MARK = "**Added for this job** (not part of the approved text):"
TABLE = "docs/project/PROJECT.md"  # loaded by every session and after every compaction (CLAUDE.md imports it)
HEAD = "## Trước khi làm, mở file này"
READERS = {"Explore", "Plan", "web-fetch", "claude-code-guide", "statusline-setup"}  # agents that look things up and make nothing
NEW = re.compile(r"<!-- new work: (.+?) -->\n")  # first line of a prompt for work that no approved text covers: the owner is asked
BESIDE = 600  # characters a call may say beside naming its prompt file: more is a prompt of its own


def filled(names: list[str], values: dict[str, str]) -> str:
    if not isinstance(names, list) or not names or any(
        not re.fullmatch(r"[a-z0-9-]+\.md", n) or (BRIEFS / n).resolve().parent != BRIEFS for n in names
    ):
        raise ValueError("Expected approved Markdown filenames in problems/briefs/")
    text = "\n\n".join((BRIEFS / n).read_text(encoding="utf8").strip() for n in names)
    for k, v in values.items():
        text = text.replace("{" + k + "}", v)
    return text


def fill(names: str, out: str, *rest: str) -> int:
    add, values = None, {}
    rest = list(rest)
    while rest:
        a = rest.pop(0)
        if a == "--add":
            add = pathlib.Path(rest.pop(0)).read_text(encoding="utf8").strip()
        else:
            k, v = a.split("=", 1)
            values[k] = v
    files = names.split(",")
    text = filled(files, values)
    head = f"<!-- approved: {json.dumps({'files': files, 'values': values}, ensure_ascii=False)} -->"
    pathlib.Path(out).write_text(head + "\n" + text + (f"\n\n{MARK}\n\n{add}" if add else "") + "\n", encoding="utf8")
    left = sorted(set(re.findall(r"\{[a-z_]+\}", text)))
    print(f"{out}: from {names}" + (f"; still to fill in: {', '.join(left)}" if left else ""))
    return check(out)


def check(prompt: str) -> int:
    text = pathlib.Path(prompt).read_text(encoding="utf8")
    m = re.match(r"<!-- approved: (\{.*\}) -->\n", text)
    if not m:
        print(f"{prompt}: names no approved text. Make it with `brief.py fill`; the list is in problems/briefs/README.md")
        return 1
    source = json.loads(m.group(1))
    want = [l.strip() for l in filled(source["files"], source["values"]).splitlines() if l.strip()]
    have = [l.strip() for l in text[m.end():].splitlines() if l.strip()]
    gone, new = [l for l in want if l not in set(have)], [l for l in have if l not in set(want) and l != MARK]
    print(f"{prompt}: {len(want) - len(gone)} of {len(want)} approved lines kept, {len(new)} added")
    for l in gone:
        print("  missing or changed:", l[:200])
    for l in new:
        print("  added:", l[:200])
    return 1 if gone else 0


def tracked(*patterns: str) -> list[str]:
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", *patterns], cwd=ROOT, capture_output=True, text=True, check=True)
    return [f for f in out.stdout.splitlines() if (ROOT / f).is_file()]


def map_() -> int:
    page = (ROOT / TABLE).read_text(encoding="utf8")
    if HEAD not in page:
        print(f"{TABLE} has no section `{HEAD}`")
        return 1
    table = page.split(HEAD, 1)[1].split("\n## ", 1)[0]
    named = set(re.findall(r"`([^`\s]+)`", table))
    errors = [f"the table names {p}, which is not there" for p in sorted(named) if "/" in p and "<" not in p and not p.startswith("data/") and not (ROOT / p).exists()]
    covered = lambda f: f in named or any(p.endswith("/") and f.startswith(p) for p in named)
    # guides: every page of the repository that is no problem page and no item of docs/project
    for f in tracked("*.md"):
        parts = f.split("/")
        if parts[0] == "problems" and len(parts) > 2 and parts[1] not in ("briefs", "syllabus"):
            continue
        if f.startswith("docs/project/") and not f.startswith("docs/project/reference/") or f.startswith("problems/briefs/") and f != "problems/briefs/README.md":
            continue
        if not covered(f):
            errors.append(f"{f} is a guide that the table does not name: say before which job it is read")
    # prompts and tools: named in the README of their folder, or where the repository is described
    readme = (BRIEFS / "README.md").read_text(encoding="utf8")
    wide = readme + page + "".join((ROOT / f).read_text(encoding="utf8") for f in ("AGENTS.md", "CLAUDE.md", "REPO.md", "README.md", "DEPLOY.md", "shorts/README.md", "concepts/README.md", "problems/AUTHORING.md"))
    for f in tracked("problems/briefs/*.md"):
        if f != "problems/briefs/README.md" and f"`{pathlib.Path(f).name}`" not in readme:
            errors.append(f"{f} is a prompt that problems/briefs/README.md does not name")
    for f in tracked("problems/briefs/tools/*", "web/scripts/*"):
        if pathlib.Path(f).name not in wide:
            errors.append(f"{f} is a tool that no guide names")
    for name in re.findall(r"`([a-z0-9-]+\.md)`", readme):
        if not (BRIEFS / name).is_file():
            errors.append(f"problems/briefs/README.md names {name}, which is not there")
    print("\n".join(errors) or f"the table and the prompts are complete: {len(named)} places named")
    return 1 if errors else 0


def said(command, *args) -> tuple[int, str]:
    with contextlib.redirect_stdout(io.StringIO()) as out:
        code = command(*args)
    return code, out.getvalue().strip()


def judged(tool: str, given: dict) -> dict:
    """What the hook answers: {} lets the call through, `deny` refuses it, `ask` leaves it to the owner."""
    no = lambda why: {"permissionDecision": "deny", "permissionDecisionReason": why + " (problems/briefs/README.md; the owner's rule)"}
    if tool == "Agent" and given.get("subagent_type") in READERS:
        return {}
    text = str(given.get("prompt" if tool == "Agent" else "message") or "")
    named = re.search(r"[^\s`'\"()<>]+\.md\b", text)
    if tool == "SendMessage" and not (named and re.search(r"\byour prompt\b", text)):
        return {}  # an answer or a remark to an agent at work, not a new job
    if not named:
        return no("This names no prompt file. Find the row of the job, make the prompt with `brief.py fill`, tell the owner the lines that differ, and start the agent with: Read `<file>` first: it is your prompt")
    path = (ROOT / named.group(0)).resolve()
    if not path.is_relative_to(ROOT):
        return no("Keep prompt files inside this repository")
    if not path.is_file():
        return no(f"{path} is not there: save the prompt before starting the agent")
    if tool == "Agent" and len(text) - len(named.group(0)) > BESIDE:
        return no("The call itself says too much beside its prompt file: put it into the file with `brief.py fill … --add`, where the owner can see it")
    if path.parent == BRIEFS and re.fullmatch(r"[a-z0-9-]+\.md", path.name):
        return {}  # an approved text as it is
    body = path.read_text(encoding="utf8")
    if new := NEW.match(body):
        return {"permissionDecision": "ask", "permissionDecisionReason": f"Lời giao {path.name} không có gốc từ bản nào đã duyệt. Lý do Claude ghi: {new.group(1)}"}
    if not (m := re.match(r"<!-- approved: (\{.*\}) -->\n", body)) or not json.loads(m.group(1)).get("files"):
        return no(f"{path} names no approved text. Make it with `brief.py fill`; if no row covers the job, begin the file with `<!-- new work: why no approved text fits -->` and the owner is asked")
    code, report = said(check, str(path))
    if code:
        return no("The approved lines have changed. Restore them with brief.py fill before dispatch.")
    kept = re.search(r": (\d+) of (\d+) approved lines kept, (\d+) added", report)
    files = ", ".join(json.loads(m.group(1))["files"])
    return {"additionalContext": report, "systemMessage": f"Lời giao {path.name}, từ {files}: giữ {kept[1]}/{kept[2]} dòng đã duyệt, thêm {kept[3]} dòng."}


def codex_call(tool, given):
    name = re.sub(r"^multi_agent_v1[._]+", "", tool)
    if name not in {"Agent", "SendMessage", "spawn_agent", "send_input"}:
        raise ValueError("Unknown agent tool")
    items = given.get("items") or []
    if any(item.get("type") != "text" for item in items):
        raise ValueError("Use a text reference to the prompt file")
    message = "\n".join(filter(None, [given.get("prompt"), given.get("message"), *(i["text"] for i in items)]))
    if name in {"Agent", "spawn_agent"}:
        return "Agent", {"prompt": message}
    return "SendMessage", {"message": message}


def guard(codex=False) -> int:
    try:
        call = json.load(sys.stdin)
        args = call["tool_name"], call["tool_input"]
        answer = judged(*(codex_call(*args) if codex else args))
        if codex and answer.get("permissionDecision") == "ask":
            # Codex ignores "ask" on PreToolUse. Never let that become a silent approval.
            answer["permissionDecision"] = "deny"
            answer["permissionDecisionReason"] = "Ask the owner to approve the new brief and register it first."
    except Exception as e:  # a guard that breaks refuses, it does not let through
        answer = {"permissionDecision": "deny", "permissionDecisionReason": f"brief.py guard broke ({type(e).__name__}: {e}): mend problems/briefs/tools/brief.py"}
    shown = answer.pop("systemMessage", None)
    if answer:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", **answer}} | ({"systemMessage": shown} if shown else {}), ensure_ascii=False))
    return 0


def before_compact():
    print(json.dumps({"systemMessage": "Trước compaction, kiểm tra tiến độ, quyết định và câu hỏi còn chờ trong W-026 và agents.txt."}, ensure_ascii=False))
    return 0


def start(codex=False) -> int:
    try:
        code, report = said(map_)
    except Exception as e:
        code, report = 1, f"brief.py map broke ({type(e).__name__}: {e})"
    context = f"Guides, prompts and tools (`brief.py map`): {report}\nBefore any job open what the table `{HEAD[3:]}` of {TABLE} names for it; prompts for agents only through `brief.py fill`."
    out = {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": context}}
    if code:
        out["systemMessage"] = "Bảng tra tài liệu đang thiếu hoặc sai:\n" + report
    if codex:
        messages = [context, "Read AGENTS.md, REPO.md, docs/project/STORY.md and docs/project/PROJECT.md before work."]
        try:
            checker = pathlib.Path.home() / ".agents/skills/wayfold/check.mjs"
            result = subprocess.run(["node", str(checker), "docs/project", "--start", "--host=both"],
                                    cwd=ROOT, text=True, capture_output=True, timeout=12)
            messages.append(result.stdout)
            if result.returncode:
                raise RuntimeError("Wayfold check failed")
        except (OSError, RuntimeError, subprocess.TimeoutExpired):
            warning = "Kiểm tra lại Node và Wayfold. Chạy lệnh --start trong AGENTS.md trước khi làm."
            out["systemMessage"] = (out.get("systemMessage", "") + "\n" + warning).strip()
            messages.append(warning)
        for work in (ROOT / "docs/project/work").glob("W-026-*.md"):
            now = work.read_text(encoding="utf8").partition("**Now**")[2].split("\n\n", 1)[0]
            if now:
                messages.append("W-026 **Now**" + now)
        out["hookSpecificOutput"]["additionalContext"] = "\n".join(messages)
    print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    commands = {"fill": fill, "check": check, "map": map_, "guard": guard, "start": start}
    commands.update({"codex-start": lambda: start(True), "codex-guard": lambda: guard(True), "before-compact": before_compact})
    if len(sys.argv) < 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    sys.exit(commands[sys.argv[1]](*sys.argv[2:]))
