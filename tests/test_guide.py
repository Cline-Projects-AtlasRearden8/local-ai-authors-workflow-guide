"""Automated tests for the Local AI Authors Workflow Guide.

These tests verify the guide is complete, properly structured, and free
of stubs/placeholders. They run offline without network access.
"""

import pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent


def test_license_file_exists():
    """LICENSE must exist with the correct copyright line."""
    license_path = BASE / "LICENSE"
    assert license_path.is_file(), "LICENSE file missing"
    content = license_path.read_text()
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in content, (
        "LICENSE missing required copyright line"
    )


def test_readme_exists_with_usage():
    """README.md must exist with a Usage section containing copy-paste commands."""
    readme_path = BASE / "README.md"
    assert readme_path.is_file(), "README.md missing"
    content = readme_path.read_text()
    assert "Usage" in content, "README.md missing 'Usage' section"
    assert "copy-paste" in content.lower() or "curl" in content, (
        "README.md Usage section must have copy-paste commands"
    )


def test_idea_md_has_verdict_build():
    """idea.md must exist and have VERDICT: BUILD (not REJECT)."""
    idea_path = BASE / "idea.md"
    assert idea_path.is_file(), "idea.md missing"
    content = idea_path.read_text()
    assert "VERDICT: BUILD" in content, "idea.md must have VERDICT: BUILD"
    assert "VERDICT: REJECT" not in content, "idea.md must not have VERDICT: REJECT"


def test_minimum_doc_content():
    """Guide docs must have at least 3000 total words across 3+ docs."""
    docs_dir = BASE / "docs"
    md_files = list(docs_dir.glob("*.md"))
    total_words = 0
    for f in md_files:
        words = len(f.read_text().split())
        total_words += words
    assert total_words >= 3000, (
        f"Total words across docs ({total_words}) below 3000 minimum"
    )


def test_at_least_three_doc_files():
    """At least 3 doc markdown files must exist."""
    docs_dir = BASE / "docs"
    md_files = list(docs_dir.glob("*.md"))
    assert len(md_files) >= 3, (
        f"Expected 3+ doc files, found {len(md_files)}: {[f.name for f in md_files]}"
    )


def test_no_stubs_or_placeholders():
    """No stubs, TODOs, or placeholder content in guide docs."""
    docs_dir = BASE / "docs"
    md_files = list(docs_dir.glob("*.md"))
    for f in md_files:
        content = f.read_text()
        # Check for common placeholder patterns
        assert "[TODO" not in content, f"{f.name} contains [TODO"
        assert "[FIXME" not in content, f"{f.name} contains [FIXME"
        assert "[PLACEHOLDER" not in content, f"{f.name} contains [PLACEHOLDER"


def test_guide_covers_required_topics():
    """Guide must cover generation, research, repurposing, and citation."""
    docs_dir = BASE / "docs"
    full_text = ""
    for f in docs_dir.glob("*.md"):
        full_text += f.read_text() + " "

    required_topics = [
        "outline generation",
        "research shortcut",
        "text repurposing",
        "citation management",
    ]
    for topic in required_topics:
        assert topic.lower() in full_text.lower(), (
            f"Guide missing coverage of: {topic}"
        )


def test_mit_license_copyright():
    """LICENSE must have exact copyright line: Copyright (c) 2026 Asdale Dynamics, LLC."""
    license_path = BASE / "LICENSE"
    content = license_path.read_text()
    expected = "Copyright (c) 2026 Asdale Dynamics, LLC"
    assert expected in content, f"License missing exact line: {expected}"


def test_readme_credits_asdale():
    """README must credit Asdale Dynamics, LLC."""
    readme_path = BASE / "README.md"
    content = readme_path.read_text()
    assert "Asdale Dynamics, LLC" in content, (
        "README must credit Asdale Dynamics, LLC"
    )


def test_git_initialized():
    """Git must be initialized in the project root."""
    assert (BASE / ".git").is_dir(), "Git not initialized"


def test_no_github_workflows():
    """No .github/workflows directory should exist."""
    assert not (BASE / ".github" / "workflows").is_dir(), (
        ".github/workflows should not exist per task requirements"
    )