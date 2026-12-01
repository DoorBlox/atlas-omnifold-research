"""Regression tests for actual continuity and recovery failure modes.

Fixtures model the adapter contract, not the scientific calculation. The existing
research validator remains responsible for its real release checks in repository CI.
"""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import stat
import warnings
import zipfile

import pytest

SPEC = importlib.util.spec_from_file_location(
    "project_workflow", Path(__file__).resolve().parents[1] / "scripts/project_workflow.py")
workflow = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(workflow)


def write(root: Path, relative: str, content: str | bytes = "Fixture evidence.\n") -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content.encode() if isinstance(content, str) else content)


def save_state(root: Path, state: dict, *, handoff: bool = True) -> None:
    text = "# Sole current checkpoint\n\n" + workflow.START + "\n```json\n"
    text += json.dumps(state, indent=2) + "\n```\n" + workflow.END + "\n"
    write(root, workflow.STATE, text)
    if handoff:
        write(root, workflow.HANDOFF, workflow.render_state(state))


@pytest.fixture
def project(tmp_path, monkeypatch):
    root = tmp_path / "project"
    root.mkdir()
    state = {
        "schema_version": 1,
        "repository": {"full_name": workflow.PROJECT, "default_branch": "main", "visibility": "public"},
        "timezone": "Asia/Jakarta", "updated_at": "2026-12-02",
        "kit": {"repository": workflow.KIT, "revision": workflow.KIT_SHA, "route": "preserve-and-adapt"},
        "phase": "building",
        "migration": {"status": "in_progress", "blueprint": "plans/MIGRATION.md",
                      "preservation": "docs/migrations/PRESERVATION.md", "receipt": "docs/migrations/RECEIPT.md",
                      "recovery_receipt": None, "base_revision": "a" * 40, "candidate_revision": None},
        "purpose": "Independent descriptive analysis of the 2024 ATLAS event-weight release.",
        "objective": "Review KTI evidence and prepare presentation readiness.",
        "selected_manuscript": {"filename": workflow.MANUSCRIPT, "sha256": workflow.MANUSCRIPT_SHA,
                                "repository_path": None, "availability": "missing", "source_id": "manuscript-current",
                                "publication_authorization": "AUTH-MANUSCRIPT"},
        "scientific_gates": dict(workflow.GATES),
        "next_action": {"id": "W4-PREP", "title": "Prepare citation evidence and obtain the selected DOCX", "issue_url": None},
        "blockers": [{"id": "SOURCE-DOCX", "source_id": "manuscript-current", "why": "Selected bytes unavailable",
                      "unblock": "Attach the selected author manuscript"}],
        "open_issues": [{"url": "https://github.com/DoorBlox/atlas-omnifold-research/issues/2",
                         "role": "Deferred inference questions", "status": "open"}],
        "evidence": [{"label": "Frozen release", "path": "results/four-cell-v1/manifest.json"}],
        "ownership": [{"task": "migration", "agent": "integrator", "paths": ["docs", "plans"]}],
        "links": {"knowledge_index": "docs/KNOWLEDGE_INDEX.md", "authorizations": "docs/AUTHORIZATIONS.md",
                  "sources": "docs/SOURCES.json", "plan": "plans/RESEARCH_PLAN.md", "issues": "docs/ISSUE_REGISTER.md",
                  "capabilities": "docs/migrations/CAPABILITIES.json"},
    }
    sources = {"schema_version": 1, "sources": [
        {"id": "manuscript-current", "title": "Author manuscript", "kind": "manuscript", "classification": "private",
         "access_status": "missing", "authority_role": "Current author text", "version_observed": "Historical identity only",
         "checked_at": "2026-12-02", "locators": [{"kind": "owner_attachment", "instruction": "Attach exact current DOCX"}],
         "limitations": ["Bytes unavailable; authorized publication has not occurred"]},
        {"id": "release-v1", "title": "Frozen release", "kind": "repository", "classification": "public",
         "access_status": "available_public", "authority_role": "Numerical evidence", "version_observed": "v1",
         "checked_at": "2026-12-02", "locators": [{"kind": "repo", "path": "results/four-cell-v1/manifest.json"}],
         "limitations": []},
        {"id": "school-source", "title": "School requirement source", "kind": "google_document", "classification": "private",
         "access_status": "inspected_private", "authority_role": "School criteria", "version_observed": "Inspected text only",
         "checked_at": "2026-12-02", "locators": [{"kind": "url", "url": "https://docs.google.com/document/d/EXAMPLE/edit"}],
         "limitations": ["Authorized account required; original bytes are not public"]},
    ]}
    for relative in ["AGENTS.md", "README.md", workflow.CUSTODY_README, "requirements.txt", *state["links"].values(),
                     state["migration"]["blueprint"], state["migration"]["preservation"], state["migration"]["receipt"],
                     "results/four-cell-v1/manifest.json"]:
        write(root, relative)
    write(root, "docs/SOURCES.json", json.dumps(sources))
    write(root, "docs/AUTHORIZATIONS.md", "# Grants\n\n## AUTH-MANUSCRIPT\n- **Status:** active\n"
          + "- **Scope:** public-github-selected-manuscript\n"
          + "Public GitHub publication of " + workflow.MANUSCRIPT + " with SHA-256 " + workflow.MANUSCRIPT_SHA + ".\n")
    write(root, state["migration"]["receipt"], "# Migration receipt — 2026-12-02\n")
    write(root, "scripts/validate_research_docs.py", "print('PASS: fixture legacy gate')\n")
    save_state(root, state)
    indexed = {p.relative_to(root).as_posix(): workflow.git_blob(p.read_bytes()) for p in root.rglob("*") if p.is_file()}
    monkeypatch.setattr(workflow, "indexed_files", lambda target: indexed if target == root else {})
    return root, state, sources


def test_single_checkpoint_generates_handoff_and_detects_drift(project):
    root, state, _ = project
    workflow.validate(root)
    state["objective"] = "A later substantive objective"
    save_state(root, state, handoff=False)
    with pytest.raises(workflow.Invalid, match="Stale generated handoff"):
        workflow.validate(root, legacy=False)
    assert workflow.main(["handoff", "--root", str(root), "--write"]) == 0
    workflow.validate(root)
    assert "later substantive objective" in (root / workflow.HANDOFF).read_text()


def test_marked_state_cannot_hide_duplicate_keys_or_competing_checkpoint(project):
    root, _, _ = project
    text = (root / workflow.STATE).read_text()
    write(root, workflow.STATE, text.replace('"schema_version": 1,', '"schema_version": 1, "schema_version": 1,'))
    with pytest.raises(workflow.Invalid, match="Duplicate JSON key"):
        workflow.validate(root, legacy=False)
    write(root, workflow.STATE, text + "\n" + workflow.START)
    with pytest.raises(workflow.Invalid, match="exactly one"):
        workflow.validate(root, legacy=False)
    write(root, workflow.STATE, text)
    write(root, ".continuity/state.json", "{}")
    with pytest.raises(workflow.Invalid, match="Competing"):
        workflow.validate(root, legacy=False)


@pytest.mark.parametrize("change,expected", [
    (lambda s: s["scientific_gates"].update(G15="GO"), "Scientific gates"),
    (lambda s: s["selected_manuscript"].update(filename="Manuscript_v0.6.docx"), "manuscript identity"),
    (lambda s: s.update(blockers=[]), "precise blocker"),
    (lambda s: s["selected_manuscript"].update(source_id="nonexistent"), "source ID"),
    (lambda s: s["next_action"].update(issue_url="https://github.com/DoorBlox/orbit/issues/2"), "Issue must belong"),
])
def test_recovery_keeps_scientific_and_source_authority(project, change, expected):
    root, state, _ = project
    change(state)
    save_state(root, state)
    with pytest.raises(workflow.Invalid, match=expected):
        workflow.validate(root, legacy=False)


def test_ready_requires_recovery_evidence_and_cleared_writer_claims(project):
    root, state, _ = project
    state["phase"] = "ready"
    save_state(root, state)
    with pytest.raises(workflow.Invalid, match="Ready requires"):
        workflow.validate(root, legacy=False)
    state["migration"]["status"] = "complete"
    save_state(root, state)
    with pytest.raises(workflow.Invalid, match="recovery evidence"):
        workflow.validate(root, legacy=False)
    state["migration"].update(recovery_receipt="docs/migrations/RECOVERY.md", candidate_revision="b" * 40)
    write(root, "docs/migrations/RECOVERY.md", "Read-only fresh-context test receipt 2026-12-02. Candidate: " + "b" * 40)
    save_state(root, state)
    with pytest.raises(workflow.Invalid, match="cleared ownership"):
        workflow.validate(root, legacy=False)
    state["ownership"] = []
    save_state(root, state)
    workflow.validate(root, legacy=False)


@pytest.mark.parametrize("mode", ["undated", "wrong_candidate", "zero_candidate"])
def test_ready_cannot_claim_unbound_recovery_evidence(project, mode):
    root, state, _ = project
    state["phase"], state["ownership"] = "ready", []
    state["migration"].update(status="complete", recovery_receipt="docs/migrations/RECOVERY.md", candidate_revision="b" * 40)
    receipt = "2026-12-02 candidate " + "b" * 40
    if mode == "undated":
        receipt = "candidate " + "b" * 40
    elif mode == "wrong_candidate":
        receipt = "2026-12-02 candidate " + "c" * 40
    else:
        state["migration"]["candidate_revision"] = "0" * 40
        receipt = "2026-12-02 candidate " + "0" * 40
    write(root, "docs/migrations/RECOVERY.md", receipt)
    save_state(root, state)
    with pytest.raises(workflow.Invalid):
        workflow.validate(root, legacy=False)


def test_overlapping_path_claims_are_rejected(project):
    root, state, _ = project
    state["ownership"].append({"task": "review", "agent": "other", "paths": ["docs/review.md"]})
    save_state(root, state)
    with pytest.raises(workflow.Invalid, match="Overlapping"):
        workflow.validate(root, legacy=False)


def test_private_source_cannot_become_a_public_repo_locator(project):
    root, _, sources = project
    sources["sources"][2]["locators"] = [{"kind": "repo", "path": "docs/PRIVATE_EXPORT.md"}]
    write(root, "docs/PRIVATE_EXPORT.md", "Private source material")
    write(root, "docs/SOURCES.json", json.dumps(sources))
    with pytest.raises(workflow.Invalid, match="Private source bytes"):
        workflow.validate(root, legacy=False)


def test_publication_requires_exact_registered_manuscript_hash_and_grant(project, monkeypatch):
    root, state, sources = project
    data = b"Synthetic manuscript bytes, never an actual author file"
    digest = hashlib.sha256(data).hexdigest()
    monkeypatch.setattr(workflow, "MANUSCRIPT_SHA", digest)
    path = "manuscripts/current/" + workflow.MANUSCRIPT
    state["selected_manuscript"].update(availability="available", repository_path=path, sha256=digest)
    sources["sources"][0].update(classification="public", access_status="available_public",
                                  locators=[{"kind": "repo", "path": path}])
    write(root, path, data)
    write(root, "docs/SOURCES.json", json.dumps(sources))
    write(root, "docs/AUTHORIZATIONS.md", "## AUTH-MANUSCRIPT\n- **Status:** active\n"
          + "- **Scope:** public-github-selected-manuscript\nPublic GitHub publication of "
          + workflow.MANUSCRIPT + " with SHA-256 " + digest)
    save_state(root, state)
    workflow.validate(root, legacy=False)
    write(root, path, b"Wrong edition")
    with pytest.raises(workflow.Invalid, match="checksum mismatch"):
        workflow.validate(root, legacy=False)
    write(root, path, data)
    write(root, "docs/AUTHORIZATIONS.md", "No grant recorded")
    with pytest.raises(workflow.Invalid, match="authorization record missing"):
        workflow.validate(root, legacy=False)


@pytest.mark.parametrize("status", ["denied", "revoked", "pending"])
def test_inactive_grant_cannot_be_recovered_as_publication_permission(project, status):
    root, _, _ = project
    path = root / "docs/AUTHORIZATIONS.md"
    path.write_text(path.read_text().replace("**Status:** active", "**Status:** " + status))
    with pytest.raises(workflow.Invalid, match="not explicitly active"):
        workflow.validate(root, legacy=False)


def test_active_private_editing_grant_does_not_authorize_publication(project):
    root, _, _ = project
    path = root / "docs/AUTHORIZATIONS.md"
    path.write_text(path.read_text().replace("**Scope:** public-github-selected-manuscript",
                                            "**Scope:** private editing; Public GitHub publication is prohibited"))
    with pytest.raises(workflow.Invalid, match="affirmative public publication scope"):
        workflow.validate(root, legacy=False)


def test_private_history_can_point_to_explicit_public_metadata(project):
    root, _, sources = project
    source = sources["sources"][2]
    source.update(kind="metadata", access_status="metadata_only", locators=[
        {"kind": "repo", "path": "docs/KNOWLEDGE_INDEX.md", "role": "metadata"},
        {"kind": "owner_attachment", "instruction": "Request private original when actually needed"}])
    write(root, "docs/SOURCES.json", json.dumps(sources))
    workflow.validate(root, legacy=False)


@pytest.mark.parametrize("relative", ["AGENTS.md", "manuscripts/README.md"])
def test_recovery_requires_its_advertised_authority_entrypoint(project, relative):
    root, _, _ = project
    (root / relative).unlink()
    with pytest.raises(workflow.Invalid, match="Missing file:"):
        workflow.validate(root, legacy=False)


def test_symlink_cannot_supply_checkpoint_evidence(project, tmp_path):
    root, state, _ = project
    outside = tmp_path / "outside.md"
    outside.write_text("Uncontrolled evidence")
    target = root / state["links"]["knowledge_index"]
    target.unlink()
    target.symlink_to(outside)
    with pytest.raises(workflow.Invalid, match="Symlink"):
        workflow.validate(root, legacy=False)


def test_legacy_science_gate_failure_is_not_bypassed(project):
    root, _, _ = project
    write(root, "scripts/validate_research_docs.py", "raise SystemExit('Frozen release checksum mismatch')\n")
    with pytest.raises(workflow.Invalid, match="Existing research validator failed"):
        workflow.validate(root)


def test_migration_preservation_rejects_changed_protected_bytes(project, tmp_path, monkeypatch):
    root, _, _ = project
    write(root, "src/result.py", "locked bytes\n")
    oid = hashlib.sha1(b"blob 13\0locked bytes\n").hexdigest()
    monkeypatch.setattr(workflow, "git_tree", lambda target, revision: {"src/result.py": oid})
    baseline = {"repository": workflow.PROJECT, "base_revision": "a" * 40,
                "files": [{"path": "src/result.py", "sha256": hashlib.sha256(b"locked bytes\n").hexdigest(),
                           "git_blob": oid, "protected": True}]}
    manifest = tmp_path / "baseline.json"
    manifest.write_text(json.dumps(baseline))
    assert workflow.preserve(root, manifest) == 1
    write(root, "src/result.py", "changed bytes\n")
    with pytest.raises(workflow.Invalid, match="Protected content changed"):
        workflow.preserve(root, manifest)
    baseline["files"][0]["sha256"] = hashlib.sha256(b"changed bytes\n").hexdigest()
    manifest.write_text(json.dumps(baseline))
    with pytest.raises(workflow.Invalid, match="differs from baseline Git blob"):
        workflow.preserve(root, manifest)
    baseline["files"][0]["protected"] = False
    manifest.write_text(json.dumps(baseline))
    with pytest.raises(workflow.Invalid, match="protection removed"):
        workflow.preserve(root, manifest)


def test_bundle_roundtrip_keeps_access_limits_but_excludes_unapproved_material(project, tmp_path):
    root, _, _ = project
    write(root, "work/private.md", "not public")
    write(root, "project_sources/private.md", "not public")
    write(root, "docs/untracked_school_source.txt", "private import inside an otherwise public directory")
    write(root, ".env", "TEST_SECRET=not-real")
    write(root, "manuscripts/unregistered.docx", b"not registered")
    write(root, "manuscripts/unrelated.md", "Not the authorized custody README")
    # Even indexed files under manuscripts/ require the exact custody or DOCX exception.
    for relative in ("manuscripts/unregistered.docx", "manuscripts/unrelated.md"):
        workflow.indexed_files(root)[relative] = workflow.git_blob((root / relative).read_bytes())
    output = tmp_path / "recovery.zip"
    workflow.bundle(root, output)
    assert workflow.check_bundle(output) > 5
    with zipfile.ZipFile(output) as archive:
        assert "work/private.md" not in archive.namelist()
        assert "project_sources/private.md" not in archive.namelist()
        assert "docs/untracked_school_source.txt" not in archive.namelist()
        assert ".env" not in archive.namelist()
        assert "manuscripts/unregistered.docx" not in archive.namelist()
        assert "manuscripts/unrelated.md" not in archive.namelist()
        assert archive.read("manuscripts/README.md") == (root / "manuscripts/README.md").read_bytes()
        manifest = json.loads(archive.read("MANIFEST.json"))
        limits = {item["id"]: item for item in manifest["source_limitations"]}
        assert limits["manuscript-current"]["access_status"] == "missing"
        assert limits["school-source"]["access_status"] == "inspected_private"
    with pytest.raises(workflow.Invalid, match="outside the repository"):
        workflow.bundle(root, root / "recovery.zip")


def test_unstaged_private_edit_to_indexed_document_cannot_enter_bundle(project, tmp_path):
    root, _, _ = project
    write(root, "README.md", "Unstaged private source text")
    with pytest.raises(workflow.Invalid, match="Unstaged content"):
        workflow.bundle(root, tmp_path / "must-not-exist.zip")
    assert not (tmp_path / "must-not-exist.zip").exists()


def rewrite_zip(source: Path, target: Path, change) -> None:
    with zipfile.ZipFile(source) as archive:
        entries = [(copy.copy(info), archive.read(info.filename)) for info in archive.infolist()]
    entries = change(entries)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        with zipfile.ZipFile(target, "w") as archive:
            for info, data in entries:
                archive.writestr(info, data)


@pytest.mark.parametrize("mode", ["tamper", "duplicate", "traversal", "absolute", "symlink", "undeclared", "authority", "custody"])
def test_recovery_rejects_corruption_and_unsafe_archives(project, tmp_path, mode):
    root, _, _ = project
    original, changed = tmp_path / "good.zip", tmp_path / "bad.zip"
    workflow.bundle(root, original)

    def damage(entries):
        index = next(i for i, (info, _) in enumerate(entries) if info.filename == "README.md")
        info, data = entries[index]
        if mode == "tamper":
            entries[index] = (info, data + b"changed")
        elif mode == "duplicate":
            entries.append((copy.copy(info), data))
        elif mode in {"traversal", "absolute"}:
            entries.append((zipfile.ZipInfo("../escape.md" if mode == "traversal" else "/escape.md"), b"x"))
        elif mode == "symlink":
            info.external_attr = (stat.S_IFLNK | 0o777) << 16
        elif mode == "undeclared":
            entries.append((zipfile.ZipInfo("docs/undeclared.md"), b"x"))
        elif mode in {"authority", "custody"}:
            omitted = "AGENTS.md" if mode == "authority" else "manuscripts/README.md"
            entries = [(i, b) for i, b in entries if i.filename != omitted]
            mindex = next(i for i, (record, _) in enumerate(entries) if record.filename == "MANIFEST.json")
            minfo, mbytes = entries[mindex]
            manifest = json.loads(mbytes)
            manifest["files"].pop(omitted)
            entries[mindex] = (minfo, json.dumps(manifest).encode())
        return entries

    rewrite_zip(original, changed, damage)
    with pytest.raises(workflow.Invalid):
        workflow.check_bundle(changed)


def test_self_consistent_manifest_still_cannot_hide_source_access_claim_change(project, tmp_path):
    root, _, _ = project
    original, changed = tmp_path / "good.zip", tmp_path / "false-access.zip"
    workflow.bundle(root, original)

    def falsify(entries):
        index = next(i for i, (info, _) in enumerate(entries) if info.filename == "MANIFEST.json")
        info, content = entries[index]
        manifest = json.loads(content)
        manifest["source_limitations"] = []
        entries[index] = (info, json.dumps(manifest).encode())
        return entries

    rewrite_zip(original, changed, falsify)
    with pytest.raises(workflow.Invalid, match="source limitations mismatch"):
        workflow.check_bundle(changed)
