#!/usr/bin/env python3
"""Continuity adapter for the existing ATLAS layout (Python standard library).

CURRENT_STATE.md is the sole checkpoint; the root handoff is generated from its
one marked JSON object. Checks establish consistency and recoverability, not
scientific validity, source access, human approval, or GitHub enforcement.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import stat
import subprocess
import sys
import zipfile
from datetime import date, datetime
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit

PROJECT = "DoorBlox/atlas-omnifold-research"
KIT = "DoorBlox/workflow-template"
KIT_SHA = "c7d01e095dd14d7a2026781baa33ff87ffc386a5"
STATE = "docs/CURRENT_STATE.md"
HANDOFF = "CHATGPT_HANDOFF.md"
CUSTODY_README = "manuscripts/README.md"
START = "<!-- project-workflow-state:start -->"
END = "<!-- project-workflow-state:end -->"
MANUSCRIPT = "ATLAS_Four_Cell_Science_Checked_Formatted_Equations.docx"
MANUSCRIPT_SHA = "e4d3e49b19e0c683bff7340769d4c646f2c1b13791551a941308aeb0182f8e62"
GATES = {"G5": "PROVISIONAL", "G8": "UNVERIFIED", "G11": "ONE_KNOWN_TARGET_CASE",
         "G12": "UNVERIFIED", "G15": "NO-GO"}
ACCESS = {"available_public", "available_private", "inspected_private", "metadata_only",
          "missing", "denied", "partial", "unavailable"}
ROOT_FILES = {"README.md", "AGENTS.md", HANDOFF, "requirements.txt"}
PUBLIC_DIRS = {"docs", "plans", "references", "scripts", "src", "tests", "results", ".github"}
SUFFIXES = {".md", ".json", ".txt", ".py", ".yml", ".yaml", ".csv", ".svg"}
FORBIDDEN = {".git", ".env", "private", "work", "downloads", "project_sources", "__pycache__"}
MAX_FILE = 32 * 1024 * 1024
MAX_TOTAL = 128 * 1024 * 1024
BOUNDARY = "Software and workflow checks do not establish scientific calibration or human approval."
FROZEN_FILES = {"requirements.txt", ".github/workflows/atlas-phase7-lite.yml", ".github/workflows/atlas-phase7.yml",
                "docs/HANDOFF_HISTORY.md", "docs/MANUSCRIPT_REVIEW_V06_HISTORY.md",
                "docs/RUNBOOK_PHASE7_HISTORY.md", "docs/START_HERE_PRE_CHATGPT_2026-11-09.md"}


class Invalid(ValueError):
    """An unsafe or inconsistent project checkpoint."""


def require(condition: object, message: str) -> None:
    if not condition:
        raise Invalid(message)


def unique_object(pairs: list[tuple[str, object]]) -> dict:
    result: dict = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def decode_json(value: str | bytes) -> dict:
    try:
        result = json.loads(value, object_pairs_hook=unique_object)
    except (ValueError, UnicodeError) as exc:
        raise Invalid(f"Invalid JSON: {exc}") from exc
    require(isinstance(result, dict), "Expected a JSON object")
    return result


def safe_path(value: object) -> str:
    require(isinstance(value, str) and value, "Expected a nonempty relative path")
    require("\\" not in value and "\x00" not in value and ":" not in value,
            f"Unsafe path: {value!r}")
    path = PurePosixPath(value)
    require(not path.is_absolute() and all(p not in {"", ".", ".."} for p in value.split("/")),
            f"Unsafe path: {value!r}")
    require(not any(p in FORBIDDEN for p in path.parts), f"Forbidden path: {value}")
    require(not any(p.startswith(".") and not (i == 0 and p == ".github")
                    for i, p in enumerate(path.parts)), f"Hidden path not allowed: {value}")
    return value


class View:
    """Read checked disk paths or an already hash-verified in-memory archive."""

    def __init__(self, root: Path | None = None, files: dict[str, bytes] | None = None):
        self.root = root.resolve() if root is not None else None
        self.files = files

    def disk_path(self, relative: str) -> Path:
        safe_path(relative)
        require(self.root is not None, "No filesystem view")
        path = self.root
        for part in PurePosixPath(relative).parts:
            path = path / part
            require(not path.is_symlink(), f"Symlink not allowed: {relative}")
        require(path.resolve().is_relative_to(self.root), f"Path escapes root: {relative}")
        return path

    def exists(self, relative: str) -> bool:
        safe_path(relative)
        if self.files is not None:
            return relative in self.files or any(p.startswith(relative + "/") for p in self.files)
        return self.disk_path(relative).exists()

    def read(self, relative: str) -> bytes:
        safe_path(relative)
        if self.files is not None:
            require(relative in self.files, f"Missing file: {relative}")
            return self.files[relative]
        path = self.disk_path(relative)
        require(path.is_file(), f"Missing file: {relative}")
        require(path.stat().st_size <= MAX_FILE, f"File too large: {relative}")
        return path.read_bytes()

    def text(self, relative: str) -> str:
        try:
            return self.read(relative).decode("utf-8")
        except UnicodeError as exc:
            raise Invalid(f"Expected UTF-8 text: {relative}") from exc


def state_from_text(text: str) -> dict:
    require(text.count(START) == text.count(END) == 1, "Expected exactly one marked state block")
    first, last = text.index(START) + len(START), text.index(END)
    require(first < last, "State markers are reversed")
    match = re.fullmatch(r"\s*```json\s*\n(.*?)\n```\s*", text[first:last], re.DOTALL)
    require(match is not None, "State markers must contain one fenced JSON object")
    return decode_json(match.group(1))


def is_sha(value: object, length: int = 40) -> bool:
    return isinstance(value, str) and bool(re.fullmatch(r"[a-f0-9]{%d}" % length, value))


def check_date(value: object, label: str) -> None:
    require(isinstance(value, str), f"Missing date: {label}")
    try:
        if len(value) == 10:
            date.fromisoformat(value)
        else:
            require(datetime.fromisoformat(value).tzinfo is not None, f"Timezone absent: {label}")
    except ValueError as exc:
        raise Invalid(f"Invalid date for {label}: {value}") from exc


def nonempty(value: object, label: str) -> None:
    require(isinstance(value, str) and bool(value.strip()), f"Missing {label}")


def check_issue(value: object) -> None:
    if value is not None:
        require(isinstance(value, str) and bool(re.fullmatch(
            rf"https://github\.com/{re.escape(PROJECT)}/issues/[1-9][0-9]*", value)),
            f"Issue must belong to {PROJECT}: {value}")


def manuscript_grant(text: str, identifier: str, manuscript: dict) -> None:
    """Require an active, specific grant section rather than an incidental ID."""
    pattern = rf"^##[ \t]+{re.escape(identifier)}[ \t]*\n(.*?)(?=^##[ \t]+|\Z)"
    matches = re.findall(pattern, text, flags=re.MULTILINE | re.DOTALL)
    require(len(matches) == 1, "Manuscript publication authorization record missing or duplicated")
    section = matches[0]
    statuses = re.findall(r"^[ \t]*(?:-[ \t]+)?\*\*Status:\*\*[ \t]*(\w+)[ \t]*$", section, re.MULTILINE)
    require(statuses == ["active"], "Manuscript publication authorization is not explicitly active")
    require(manuscript["filename"] in section and manuscript["sha256"] in section,
            "Manuscript authorization is not bound to the selected identity")
    scopes = re.findall(r"^[ \t]*(?:-[ \t]+)?\*\*Scope:\*\*[ \t]*([^\n]+?)[ \t]*$", section, re.MULTILINE)
    require(scopes == ["public-github-selected-manuscript"],
            "Manuscript authorization lacks exact affirmative public publication scope")


def render_state(state: dict) -> str:
    """Deterministic short handoff; all mutable content comes from one state."""
    manuscript, migration, links = state["selected_manuscript"], state["migration"], state["links"]
    rows = ["# ATLAS — current project handoff", "",
            "<!-- Generated by scripts/project_workflow.py; edit the marked state in docs/CURRENT_STATE.md. -->", "",
            f"**Checkpoint:** {state['updated_at']} ({state['timezone']}); **phase:** {state['phase']}; "
            f"**migration:** {migration['status']}.", "",
            f"**Project:** `{state['repository']['full_name']}`. {state['purpose']}", "",
            f"**Current objective:** {state['objective']}", "",
            "## Recover authority", "",
            f"Read [AGENTS](AGENTS.md), [current state]({STATE}), "
            f"[knowledge index]({links['knowledge_index']}), [sources]({links['sources']}), "
            f"[authorizations]({links['authorizations']}) and the relevant source/issue.", "",
            "Resolve the live default-branch SHA and read dependent files at that same revision before editing. "
            "An earlier candidate SHA is recovery evidence, not the containing commit's identity.", "",
            "## Selected author manuscript", "",
            f"**File:** `{manuscript['filename']}`", "", f"**SHA-256:** `{manuscript['sha256']}`", "",
            f"**Availability:** `{manuscript['availability']}`; source `{manuscript['source_id']}`.", ""]
    if manuscript["repository_path"]:
        rows += [f"[Verified manuscript]({manuscript['repository_path']}).", ""]
    else:
        rows += ["Actual selected DOCX bytes are unavailable here. Obtain the exact author file; "
                 "do not substitute assistant v0.6 or an unverified Google Docs copy.", ""]
    rows += ["Preserve the author's voice and identify revisions separately. Publication permission is limited "
             f"by `{manuscript['publication_authorization']}` in the authorization record.", "",
             "## Scientific boundaries", "",
             "; ".join(f"**{key} {value}**" for key, value in state["scientific_gates"].items()) + ".", "",
             BOUNDARY + " Keep the frozen numerical release and its scientific limits intact.", "",
             "## Next action", "",
             f"**{state['next_action']['id']}: {state['next_action']['title']}**", ""]
    if state["next_action"].get("issue_url"):
        rows += [f"[Action issue]({state['next_action']['issue_url']}).", ""]
    for blocker in state["blockers"]:
        rows += [f"- **{blocker['id']}:** {blocker['why']} Next input: {blocker['unblock']}"]
    if state["blockers"]:
        rows.append("")
    rows += [f"Detailed work: [research plan]({links['plan']}) and [issues]({links['issues']}).", "",
             "## Evidence and capabilities", ""]
    rows += [f"- [{item['label']}]({item['path']})" for item in state["evidence"]]
    rows += [f"- [Capability observations]({links['capabilities']})",
             f"- [Migration receipt]({migration['receipt']})"]
    if migration.get("recovery_receipt"):
        rows.append(f"- [Fresh-context recovery]({migration['recovery_receipt']})")
    if migration.get("candidate_revision"):
        rows.append(f"- Recovery candidate: `{migration['candidate_revision']}`")
    rows += ["", "Continue routine reversible work and verified workflow publication within the recorded grant. "
             "Do not expose other private material, spend, deploy, submit or send external messages without "
             "applicable explicit authority. Preserve platform approvals and existing protections. "
             "No unattended assistant work is implied.", ""]
    return "\n".join(rows)


def validate_view(view: View, *, check_handoff: bool = True, visibility: str | None = None,
                  expected_repo: str = PROJECT) -> tuple[dict, dict]:
    if view.root is not None:
        require(not (view.root / ".continuity/state.json").exists(), "Competing .continuity state exists")
    state = state_from_text(view.text(STATE))
    view.read("AGENTS.md")
    view.read("README.md")
    view.read(CUSTODY_README)
    require(state.get("schema_version") == 1, "Unsupported state schema")
    repo = state.get("repository", {})
    require(repo.get("full_name") == expected_repo == PROJECT, "Repository identity mismatch")
    require(repo.get("default_branch") == "main" and repo.get("visibility") == "public",
            "Unexpected repository branch/visibility; review migration authority")
    if visibility is not None:
        require(repo["visibility"] == visibility, "Observed visibility disagrees with checkpoint")
    require(state.get("timezone") == "Asia/Jakarta", "Project timezone mismatch")
    check_date(state.get("updated_at"), "checkpoint")
    require(state.get("kit") == {"repository": KIT, "revision": KIT_SHA, "route": "preserve-and-adapt"},
            "Kit identity/revision/route mismatch")
    require(state.get("phase") in {"building", "ready", "blocked"}, "Invalid project phase")
    for name in ("purpose", "objective"):
        nonempty(state.get(name), name)
    require(all(word in state["purpose"].lower() for word in ("descriptive", "2024", "atlas")),
            "Descriptive 2024 ATLAS purpose missing")
    require(state.get("scientific_gates") == GATES, "Scientific gates changed without a reviewed new contract")
    links = state.get("links", {})
    for key in ("knowledge_index", "authorizations", "sources", "plan", "issues", "capabilities"):
        view.read(links.get(key, ""))
    require(links["sources"] == "docs/SOURCES.json", "Unexpected source catalog")
    catalog = decode_json(view.read(links["sources"]))
    require(catalog.get("schema_version") == 1 and isinstance(catalog.get("sources"), list),
            "Invalid source catalog")
    sources: dict[str, dict] = {}
    for source in catalog["sources"]:
        require(isinstance(source, dict), "Malformed source")
        for key in ("id", "title", "kind", "authority_role", "version_observed"):
            nonempty(source.get(key), f"source {key}")
        require(source["id"] not in sources, f"Duplicate source ID: {source['id']}")
        sources[source["id"]] = source
        require(source.get("classification") in {"public", "private"}, "Invalid source classification")
        require(source.get("access_status") in ACCESS, "Invalid source access status")
        if source["access_status"] == "available_public":
            require(source["classification"] == "public", "Public access contradicts private source classification")
        if source["access_status"] in {"available_private", "inspected_private"}:
            require(source["classification"] == "private", "Private access contradicts public source classification")
        check_date(source.get("checked_at"), "source " + source["id"])
        require(isinstance(source.get("limitations"), list), "Source limitations must be a list")
        require(isinstance(source.get("locators"), list) and source["locators"], "Source needs a retrieval route")
        if source["access_status"] in {"missing", "metadata_only", "denied", "unavailable", "partial"}:
            require(source["limitations"], "Limited source access needs explicit limitations")
        for locator in source["locators"]:
            require(isinstance(locator, dict), "Malformed source locator")
            if locator.get("kind") == "repo":
                require(view.exists(locator.get("path", "")), f"Missing repository source: {source['id']}")
                metadata_only = (source["kind"] == "metadata" and source["access_status"] == "metadata_only"
                                 and locator.get("role") == "metadata")
                require(source["classification"] == "public" or metadata_only,
                        "Private source bytes cannot be stored in public repository")
                if "revision" in locator:
                    require(is_sha(locator["revision"]), "Invalid source revision")
            elif locator.get("kind") == "owner_attachment":
                nonempty(locator.get("instruction"), "attachment recovery instruction")
            else:
                url = locator.get("url", "")
                require(isinstance(url, str) and urlsplit(url).scheme in {"https", "http"}
                        and bool(urlsplit(url).netloc), "Source needs a retrievable HTTP(S) locator")
    manuscript = state.get("selected_manuscript", {})
    require(manuscript.get("filename") == MANUSCRIPT and manuscript.get("sha256") == MANUSCRIPT_SHA,
            "Selected author manuscript identity changed")
    source_id = manuscript.get("source_id")
    require(source_id in sources, "Selected manuscript source ID is missing")
    authorization = manuscript.get("publication_authorization", "")
    nonempty(authorization, "manuscript publication authorization")
    manuscript_grant(view.text(links["authorizations"]), authorization, manuscript)
    blockers = state.get("blockers")
    require(isinstance(blockers, list), "Blockers must be a list")
    blocker_ids: set[str] = set()
    for blocker in blockers:
        require(isinstance(blocker, dict), "Malformed blocker")
        nonempty(blocker.get("id"), "blocker ID")
        require(blocker["id"] not in blocker_ids, "Duplicate blocker ID")
        blocker_ids.add(blocker["id"])
        require(blocker.get("source_id") in sources, "Blocker references an unknown source")
        nonempty(blocker.get("why"), "blocker reason")
        nonempty(blocker.get("unblock"), "blocker resolution input")
    if manuscript.get("availability") == "missing":
        require(manuscript.get("repository_path") is None, "Missing manuscript cannot have repository bytes")
        require(sources[source_id]["access_status"] in {"missing", "metadata_only", "denied", "unavailable"},
                "Manuscript availability contradicts source access")
        require(any(b["source_id"] == source_id for b in blockers), "Missing manuscript needs a precise blocker")
    elif manuscript.get("availability") == "available":
        path = safe_path(manuscript.get("repository_path"))
        require(path.startswith("manuscripts/") and PurePosixPath(path).name == MANUSCRIPT,
                "Manuscript must use its registered manuscripts/ path")
        require(hashlib.sha256(view.read(path)).hexdigest() == MANUSCRIPT_SHA, "Manuscript checksum mismatch")
        require(sources[source_id]["classification"] == "public"
                and sources[source_id]["access_status"] == "available_public", "Published manuscript source status mismatch")
        require(any(l.get("kind") == "repo" and l.get("path") == path for l in sources[source_id]["locators"]),
                "Manuscript source does not recover registered bytes")
    else:
        raise Invalid("Invalid selected manuscript availability")
    action = state.get("next_action", {})
    for key in ("id", "title"):
        nonempty(action.get(key), "next action " + key)
    check_issue(action.get("issue_url"))
    require(isinstance(state.get("open_issues"), list), "Open issues must be a list")
    seen_issues: set[str] = set()
    for item in state["open_issues"]:
        check_issue(item.get("url"))
        require(item.get("url") is not None and item["url"] not in seen_issues, "Missing or duplicate issue")
        seen_issues.add(item["url"])
        require(item.get("status") in {"open", "closed"}, "Invalid issue status")
        nonempty(item.get("role"), "issue role")
    require(isinstance(state.get("evidence"), list) and state["evidence"], "Evidence list is empty")
    for item in state["evidence"]:
        nonempty(item.get("label"), "evidence label")
        view.read(item.get("path", ""))
    migration = state.get("migration", {})
    require(migration.get("status") in {"in_progress", "complete"}, "Invalid migration status")
    require(is_sha(migration.get("base_revision")), "Invalid migration base revision")
    for key in ("blueprint", "preservation", "receipt"):
        view.read(migration.get(key, ""))
    if migration.get("candidate_revision") is not None:
        require(is_sha(migration["candidate_revision"]), "Invalid candidate revision")
    if migration.get("recovery_receipt") is not None:
        view.read(migration["recovery_receipt"])
    ownership = state.get("ownership")
    require(isinstance(ownership, list), "Ownership must be a list")
    claims: list[str] = []
    tasks: set[str] = set()
    for task in ownership:
        nonempty(task.get("task"), "ownership task")
        nonempty(task.get("agent"), "ownership agent")
        require(task["task"] not in tasks, "Duplicate ownership task")
        tasks.add(task["task"])
        require(isinstance(task.get("paths"), list) and task["paths"], "Ownership paths missing")
        for path in task["paths"]:
            safe_path(path)
            require(not any(path == other or path.startswith(other + "/") or other.startswith(path + "/")
                            for other in claims), "Overlapping ownership paths")
            claims.append(path)
    if migration["status"] == "complete":
        require(migration.get("recovery_receipt") and is_sha(migration.get("candidate_revision")),
                "Complete migration needs recovery evidence and tested candidate revision")
        require(migration["candidate_revision"] != "0" * 40, "Invalid all-zero candidate revision")
        for path in (migration["receipt"], migration["recovery_receipt"]):
            text = view.text(path)
            observed_dates = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", text)
            require(observed_dates, "Completed migration receipts must be dated")
            for observed in observed_dates:
                check_date(observed, "receipt")
        require(migration["candidate_revision"] in view.text(migration["recovery_receipt"]),
                "Recovery receipt does not identify the tested candidate")
    if state["phase"] == "ready":
        require(migration["status"] == "complete" and not ownership,
                "Ready requires completed migration and cleared ownership")
    generated = render_state(state)
    require(len(generated.encode()) <= 8000, "Handoff exceeds 8000-byte budget; move detail to linked records")
    if check_handoff:
        require(view.text(HANDOFF) == generated, "Stale generated handoff; run handoff --write")
    return state, catalog


def validate(root: Path, *, check_handoff: bool = True, legacy: bool = True,
             visibility: str | None = None, expected_repo: str = PROJECT) -> tuple[dict, dict]:
    result = validate_view(View(root), check_handoff=check_handoff, visibility=visibility, expected_repo=expected_repo)
    if legacy:
        script = View(root).disk_path("scripts/validate_research_docs.py")
        require(script.is_file(), "Existing research documentation validator is missing")
        completed = subprocess.run([sys.executable, str(script)], cwd=root, capture_output=True, text=True)
        require(completed.returncode == 0, "Existing research validator failed:\n" + completed.stdout + completed.stderr)
        print(completed.stdout.rstrip())
    return result


def git_output(root: Path, *arguments: str) -> bytes:
    try:
        top = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=root,
                                      stderr=subprocess.DEVNULL, text=True).strip()
        require(Path(top).resolve() == root.resolve(), "Expected the actual Git repository root")
        return subprocess.check_output(["git", *arguments], cwd=root, stderr=subprocess.DEVNULL)
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        raise Invalid("Operation requires the target Git checkout and its baseline objects") from exc


def git_tree(root: Path, revision: str) -> dict[str, str]:
    entries: dict[str, str] = {}
    for row in git_output(root, "ls-tree", "-rz", "--full-tree", revision).split(b"\0"):
        if row:
            metadata, name = row.split(b"\t", 1)
            _, kind, oid = metadata.decode().split()
            require(kind == "blob", "Preservation baseline contains an unsupported non-file object")
            entries[name.decode("utf-8")] = oid
    require(entries, "Preservation baseline tree is empty")
    return entries


def indexed_files(root: Path) -> dict[str, str]:
    """Pin filenames and bytes to the explicitly staged, conflict-free index."""
    result: dict[str, str] = {}
    for record in git_output(root, "ls-files", "--stage", "-z").split(b"\0"):
        if record:
            metadata, name = record.split(b"\t", 1)
            mode, oid, stage = metadata.decode().split()
            relative = name.decode("utf-8")
            require(stage == "0" and relative not in result, "Unmerged or duplicate Git index entry")
            require(mode in {"100644", "100755"}, f"Non-regular indexed file: {relative}")
            result[relative] = oid
    require(result, "Recovery creation requires explicitly indexed public files")
    return result


def git_blob(content: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(content)).encode() + b"\0" + content).hexdigest()


def preserve(root: Path, manifest: Path) -> int:
    baseline = decode_json(manifest.read_bytes())
    require(baseline.get("repository") == PROJECT and is_sha(baseline.get("base_revision")),
            "Invalid preservation baseline identity")
    require(isinstance(baseline.get("files"), list) and baseline["files"], "Empty preservation manifest")
    state = state_from_text(View(root).text(STATE))
    require(baseline["base_revision"] == state["migration"]["base_revision"],
            "Preservation baseline disagrees with the canonical migration base")
    original_tree = git_tree(root, baseline["base_revision"])
    require({item.get("path") for item in baseline["files"]} == set(original_tree),
            "Preservation inventory does not cover the complete baseline Git tree")
    count, paths = 0, set()
    view = View(root)
    for item in baseline["files"]:
        path = safe_path(item.get("path"))
        require(path not in paths, "Duplicate preservation path")
        paths.add(path)
        require(is_sha(item.get("sha256"), 64), "Invalid preservation digest")
        require(item.get("git_blob") == original_tree[path], f"Preservation blob disagrees with baseline Git tree: {path}")
        require(type(item.get("protected")) is bool, "Preservation flag must be boolean")
        must_protect = path in FROZEN_FILES or path.startswith(("src/", "tests/", "data/derived/", "results/"))
        require(not must_protect or item["protected"], f"Required preservation protection removed: {path}")
        content = view.read(path)
        if item["protected"]:
            require(hashlib.sha256(content).hexdigest() == item["sha256"], f"Protected content changed: {path}")
            require(git_blob(content) == original_tree[path], f"Protected content differs from baseline Git blob: {path}")
            count += 1
    require(count > 0, "No protected baseline files")
    return count


def permitted(relative: str, manuscript_path: str | None = None) -> bool:
    safe_path(relative)
    if relative == manuscript_path:
        return True
    if relative in ROOT_FILES or relative == CUSTODY_README:
        return True
    parts = PurePosixPath(relative).parts
    inside = parts[0] in PUBLIC_DIRS or (len(parts) > 2 and parts[:2] == ("data", "derived"))
    return inside and PurePosixPath(relative).suffix in SUFFIXES


def source_limits(catalog: dict) -> list[dict]:
    return [{"id": s["id"], "access_status": s["access_status"], "limitations": s["limitations"]}
            for s in catalog["sources"] if s["classification"] == "private" or s["limitations"]
            or s["access_status"] != "available_public"]


def bundle(root: Path, output: Path, *, visibility: str | None = None,
           expected_repo: str = PROJECT) -> None:
    root = root.resolve()
    require(not output.resolve().is_relative_to(root), "Recovery output must be outside the repository")
    require(not output.exists() and not output.is_symlink(), "Refusing to overwrite an existing recovery output")
    state, catalog = validate(root, visibility=visibility, expected_repo=expected_repo)
    manuscript_path = state["selected_manuscript"]["repository_path"]
    files: dict[str, bytes] = {}
    view = View(root)
    for relative, indexed_blob in indexed_files(root).items():
        try:
            allowed = permitted(relative, manuscript_path)
        except Invalid:
            continue
        if allowed:
            content = view.read(relative)
            require(git_blob(content) == indexed_blob,
                    f"Unstaged content cannot enter a recovery bundle; review and stage explicitly: {relative}")
            files[relative] = content
    require(sum(map(len, files.values())) <= MAX_TOTAL, "Recovery payload too large")
    files["RECOVERY_README.md"] = ("# ATLAS recovery snapshot\n\nRead AGENTS.md, CHATGPT_HANDOFF.md and docs/CURRENT_STATE.md. "
        "This allowlisted snapshot includes the public research/code records and their source limitations. "
        "Original private or external sources are not restored merely by their names or links. "
        "Untracked/ignored files and non-allowlisted formats (including .npy/.npz arrays) are omitted; "
        "this is not a complete raw-data or environment backup. Recover omitted public assets from the source repository. "
        "Recheck the live repository before publishing offline changes. Never execute an untrusted bundled runtime. "
        "Validation and bundle checking work without Git; creating another bundle requires the target Git checkout "
        "and explicitly indexed public files.\n\n"
        + BOUNDARY + "\n").encode()
    try:
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, stderr=subprocess.DEVNULL, text=True).strip()
        dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=root, text=True).strip())
    except (subprocess.CalledProcessError, FileNotFoundError):
        head, dirty = None, None
    manifest = {"schema_version": 1, "repository": PROJECT, "checkpoint_updated_at": state["updated_at"],
                "git_head": head, "working_tree_dirty": dirty,
                "source_limitations": source_limits(catalog),
                "selected_manuscript": state["selected_manuscript"],
                "files": {p: {"sha256": hashlib.sha256(b).hexdigest(), "size_bytes": len(b)}
                          for p, b in sorted(files.items())}}
    files["MANIFEST.json"] = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode()
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for path, data in sorted(files.items()):
            info = zipfile.ZipInfo(path, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            archive.writestr(info, data)
    check_bundle(output)


def check_bundle(path: Path, *, visibility: str | None = None, expected_repo: str = PROJECT) -> int:
    with zipfile.ZipFile(path) as archive:
        infos = archive.infolist()
        names = [i.filename for i in infos]
        require(len(names) <= 5000, "Too many recovery archive entries")
        require(len(names) == len(set(names)), "Duplicate archive entry")
        require("MANIFEST.json" in names, "Recovery manifest missing")
        require(sum(i.file_size for i in infos) <= MAX_TOTAL, "Recovery archive too large")
        for info in infos:
            safe_path(info.filename)
            require(not info.is_dir() and not stat.S_ISLNK(info.external_attr >> 16), "Archive directories/symlinks forbidden")
            require(info.file_size <= MAX_FILE, "Archive entry too large")
        manifest = decode_json(archive.read("MANIFEST.json"))
        require(manifest.get("schema_version") == 1 and manifest.get("repository") == PROJECT, "Recovery identity mismatch")
        declared = manifest.get("files")
        require(isinstance(declared, dict) and set(declared) == set(names) - {"MANIFEST.json"}, "Undeclared or missing archive payload")
        files: dict[str, bytes] = {}
        for name, record in declared.items():
            content = archive.read(name)
            require(isinstance(record, dict) and record.get("size_bytes") == len(content)
                    and record.get("sha256") == hashlib.sha256(content).hexdigest(), f"Recovery hash/size mismatch: {name}")
            files[name] = content
    state, catalog = validate_view(View(files=files), visibility=visibility, expected_repo=expected_repo)
    require(manifest.get("selected_manuscript") == state["selected_manuscript"], "Archive manuscript declaration mismatch")
    require(manifest.get("source_limitations") == source_limits(catalog), "Archive source limitations mismatch")
    require(manifest.get("checkpoint_updated_at") == state["updated_at"], "Archive checkpoint date mismatch")
    for name in files:
        require(name == "RECOVERY_README.md" or permitted(name, state["selected_manuscript"]["repository_path"]),
                f"Non-allowlisted archive file: {name}")
    return len(files)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("handoff", "validate", "preserve", "bundle"):
        command = sub.add_parser(name)
        command.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
        command.add_argument("--visibility", choices=("public", "private"))
        command.add_argument("--expected-repo", default=PROJECT)
        if name == "handoff":
            group = command.add_mutually_exclusive_group(required=True)
            group.add_argument("--write", action="store_true")
            group.add_argument("--check", action="store_true")
        elif name == "preserve":
            command.add_argument("--manifest", type=Path, required=True)
        elif name == "bundle":
            group = command.add_mutually_exclusive_group(required=True)
            group.add_argument("--output", type=Path)
            group.add_argument("--check", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "preserve":
            count = preserve(args.root, args.manifest)
            print(f"PASS: {count} protected baseline files byte-for-byte; original paths retained")
        elif args.command == "bundle":
            if args.check:
                count = check_bundle(args.check, visibility=args.visibility, expected_repo=args.expected_repo)
                print(f"PASS: {count} recovery payload files, hashes, paths and source limitations")
            else:
                bundle(args.root, args.output, visibility=args.visibility, expected_repo=args.expected_repo)
                print(f"PASS: checked recovery bundle {args.output}")
        elif args.command == "handoff" and args.write:
            state, _ = validate(args.root, check_handoff=False, legacy=False,
                                visibility=args.visibility, expected_repo=args.expected_repo)
            View(args.root).disk_path(HANDOFF).write_text(render_state(state), encoding="utf-8")
            print("PASS: generated CHATGPT_HANDOFF.md from the sole current checkpoint")
        else:
            validate(args.root, visibility=args.visibility, expected_repo=args.expected_repo)
            print("PASS: project identity, state, sources, authorizations, gates and generated handoff")
        print("BOUNDARY: " + BOUNDARY)
        return 0
    except (Invalid, OSError, KeyError, TypeError, zipfile.BadZipFile) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
