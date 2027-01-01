#!/usr/bin/env python3
"""Shared helpers for 76-sync-shared-from-gitmap.py (7-domain .ai-memory, exclusions, LF writers)."""

from __future__ import annotations

import shutil
from pathlib import Path

ALWAYS_EXCLUDED_REPOS = {"gitmap", "gitmap-v28", "deploy"}
SETUP_EXCLUDED_REPOS = {"setup", "lxdc/setup"}
FLEET_MARKERS = (
    "coding-guideline.json",
    "01-prompts",
    ".agents/skills",
    ".cursor/skills",
    ".ai-memory",
)
SCREENSHOT_IMAGE_SUFFIXES = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".bmp",
    ".svg",
    ".mp4",
}
SAMPLE_SCREENSHOT_DIRS = (
    ".ai-memory/screenshots",
    "assets/screenshots",
)
SEVEN_DOMAIN_GITKEEP_DIRS = (
    ".ai-memory/rca/new",
    ".ai-memory/rca/resolved",
    ".ai-memory/ambiguity/new",
    ".ai-memory/ambiguity/resolved",
    ".ai-memory/plans/pending",
    ".ai-memory/plans/active",
    ".ai-memory/plans/completed",
    ".ai-memory/plans/subtasks",
    ".ai-memory/plans/suggestions",
    ".ai-memory/plans/review",
)
EMPTY_ONLY_GITKEEP_DIRS = (
    ".ai-memory/learned",
    ".ai-memory/research",
)
RCA_README_SEED = """# Root Cause Analysis (RCA) & Issue Registry

Canonical registry of active and resolved issues, investigations, and 4-part RCAs.

## Structure
- `new/`: Active or pending issues requiring investigation and RCA.
- `resolved/`: Remediated issues with grounded 4-part root causes and prevention rules.

## Invariant: 4-Part RCA
1. **What Happened?** Direct symptom, observed failure, and exit code.
2. **Where Did It Originate?** Exact relative file path, line, and commit SHA.
3. **Why Did It Occur?** Underlying mechanism and runtime condition.
4. **Why Will It Never Happen Again?** Architectural guard, linter, or test.
"""
TEMPLATE_HEADERS = ("what-to-read.md", "strictly-avoid.md")
LOCAL_DELIMITER = "<!-- gitmap-local -->"
PROTECTED_MARKERS = (
    "PERMANENT_GITMAP_PROTECTED_SKILL",
    "DO NOT REMOVE OR DELETE THIS SKILL",
)


def is_setup_remote_line(line: str) -> bool:
    has_url_pair = "url" in line and "=" in line
    if not has_url_pair:
        return False

    url = line.split("=", 1)[1].strip().rstrip("/")
    is_lxdc = "lxdc/setup" in url
    is_setup_suffix = url.endswith(("/setup", "/setup.git", ":setup", ":setup.git"))

    return is_lxdc or is_setup_suffix


def has_setup_remote(repo_dir: Path) -> bool:
    git_cfg = repo_dir / ".git" / "config"
    if not git_cfg.is_file():
        return False

    text = git_cfg.read_text(encoding="utf-8", errors="ignore").lower()

    return any(is_setup_remote_line(line) for line in text.splitlines())


def is_always_excluded_target(target: Path) -> bool:
    return target.name.lower() in ALWAYS_EXCLUDED_REPOS


def is_excluded_setup_target(target: Path) -> bool:
    return target.name.lower() in SETUP_EXCLUDED_REPOS or has_setup_remote(target)


def has_fleet_marker(repo_dir: Path) -> bool:
    return any((repo_dir / marker).exists() for marker in FLEET_MARKERS)


def is_screenshot_image_rel(rel_posix: str) -> bool:
    norm = rel_posix.lower().lstrip("./")
    prefixes = ("screenshots/", ".ai-memory/screenshots/", "assets/screenshots/")
    has_shots_dir = norm.startswith(prefixes) or "/screenshots/" in norm

    return has_shots_dir and Path(norm).suffix in SCREENSHOT_IMAGE_SUFFIXES


def write_lf_text(path: Path, text: str, is_dry_run: bool) -> None:
    if is_dry_run:
        return

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.replace("\r\n", "\n"), encoding="utf-8", newline="\n")


def has_case_insensitive_file(folder: Path, target_name: str) -> bool:
    if not folder.is_dir():
        return False

    low = target_name.lower()

    return any(p.is_file() and p.name.lower() == low for p in folder.iterdir())


def ensure_gitkeep_file(folder: Path, rel_dir: str, is_dry_run: bool) -> str:
    if (folder / ".gitkeep").exists():
        return ""

    write_lf_text(folder / ".gitkeep", "", is_dry_run)

    return f"ensured {rel_dir}/.gitkeep"


def ensure_empty_dir_gitkeep(repo: Path, rel_dir: str, is_dry_run: bool) -> str:
    folder = repo / rel_dir
    is_populated = folder.is_dir() and any(folder.iterdir())
    if is_populated:
        return ""

    return ensure_gitkeep_file(folder, rel_dir, is_dry_run)


def ensure_readme_file(folder: Path, rel_path: str, content: str, is_dry_run: bool) -> str:
    if has_case_insensitive_file(folder, "readme.md"):
        return ""

    write_lf_text(folder / "readme.md", content, is_dry_run)

    return f"ensured {rel_path}"


def has_image_files(folder: Path) -> bool:
    if not folder.is_dir():
        return False

    return any(
        p.is_file() and p.suffix.lower() in SCREENSHOT_IMAGE_SUFFIXES
        for p in folder.iterdir()
    )


def ensure_shot_gitkeeps(repo: Path, is_dry_run: bool) -> list[str]:
    notes: list[str] = []
    for rel_dir in SAMPLE_SCREENSHOT_DIRS:
        if has_image_files(repo / rel_dir):
            continue
        note = ensure_gitkeep_file(repo / rel_dir, rel_dir, is_dry_run)
        if note:
            notes.append(note)
    return notes


def ensure_sample_screenshot_dirs(repo: Path, is_dry_run: bool) -> list[str]:
    shots = repo / ".ai-memory" / "screenshots"
    mem_note = ensure_readme_file(shots, ".ai-memory/screenshots/readme.md", "# UI Ground Truth Screenshots\n", is_dry_run)
    notes = [mem_note] if mem_note else []
    notes.extend(ensure_shot_gitkeeps(repo, is_dry_run))
    return notes


def collect_domain_notes(repo: Path, is_dry_run: bool) -> list[str]:
    notes = [ensure_gitkeep_file(repo / d, d, is_dry_run) for d in SEVEN_DOMAIN_GITKEEP_DIRS]
    notes.extend(ensure_empty_dir_gitkeep(repo, d, is_dry_run) for d in EMPTY_ONLY_GITKEEP_DIRS)
    return [n for n in notes if n]


def ensure_ai_memory_7domain_structure(repo: Path, is_dry_run: bool) -> list[str]:
    notes = collect_domain_notes(repo, is_dry_run)
    rca_note = ensure_readme_file(repo / ".ai-memory" / "rca", ".ai-memory/rca/readme.md", RCA_README_SEED, is_dry_run)
    if rca_note:
        notes.append(rca_note)
    notes.extend(ensure_sample_screenshot_dirs(repo, is_dry_run))
    return notes


def merge_existing_header(dst_path: Path, header: str, repo_name: str, is_dry_run: bool) -> int:
    current = dst_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if LOCAL_DELIMITER not in current:
        print(f"[WARN] {repo_name}/{dst_path.name} missing {LOCAL_DELIMITER}; left untouched")
        return 0
    _old_head, local_tail = current.split(LOCAL_DELIMITER, 1)
    combined = f"{header}\n\n{LOCAL_DELIMITER}{local_tail}"
    if combined == current:
        return 0
    write_lf_text(dst_path, combined, is_dry_run)
    return 1


def sync_one_delimited_header(tpl_path: Path, dst_path: Path, repo_name: str, is_dry_run: bool) -> int:
    if not tpl_path.is_file():
        return 0
    header = tpl_path.read_text(encoding="utf-8").replace("\r\n", "\n").rstrip("\n")
    if not dst_path.is_file():
        write_lf_text(dst_path, f"{header}\n\n{LOCAL_DELIMITER}\n\n## Repo-Local Notes\n\n", is_dry_run)
        return 1
    return merge_existing_header(dst_path, header, repo_name, is_dry_run)


def sync_delimited_headers(source: Path, target: Path, is_dry_run: bool) -> int:
    updated_count = 0
    for name in TEMPLATE_HEADERS:
        tpl_path = source / ".ai-memory" / "templates" / name
        dst_path = target / ".ai-memory" / name
        updated_count += sync_one_delimited_header(
            tpl_path,
            dst_path,
            target.name,
            is_dry_run,
        )

    return updated_count


def move_single_file(item: Path, dest: Path, is_dry_run: bool) -> str:
    if dest.exists():
        return ""

    if not is_dry_run:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(item), str(dest))

    return f"moved {dest.name}"
