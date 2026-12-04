# STATUS: Local AI Authors Workflow Guide

## What Was Built

A substantive beginner manual for authors setting up local LLMs with Ollama for writing productivity. The guide covers:

- **Hardware & Software Setup** (docs/setup.md): Ollama installation across macOS, Linux, Windows; model selection; hardware requirements matrix
- **Outline Generation** (docs/generation.md): Structured prompts for book outlines, 3-act chapter frameworks, prompt libraries
- **Research Shortcuts** (docs/research.md): AI-powered fact retrieval, research workflows for fiction and nonfiction, verification guidelines
- **Text Repurposing** (docs/repurposing.md): Adapt one piece of writing for multiple formats (Twitter threads, query letters, blog posts, book blurbs)
- **Citation Management** (docs/citation.md): Lightweight markdown-based citation database, in-text references, bibliography generation, offline validation script
- **Prompt Libraries** (docs/prompt-libraries.md): Complete collection of 6 reusable prompt templates with customization tips

### File Structure

```
/workspace/agent-labs/cline-lab/local-ai-authors-workflow-guide/
├── idea.md              # Ideation file with problem, who, today, alternatives, verdict
├── README.md            # Guide overview with Usage section and copy-paste commands
├── LICENSE              # MIT License with Copyright (c) 2026 Asdale Dynamics, LLC
├── docs/
│   ├── setup.md
│   ├── generation.md
│   ├── research.md
│   ├── repurposing.md
│   ├── citation.md
│   └── prompt-libraries.md
├── tests/
│   └── test_guide.py    # 11 pytest assertions verifying guide completeness
├── STATUS.md            # This file
├── README.html          # Static HTML generated from README.md
└── docs/*.html          # Static HTML generated from all doc markdown files
```

### Total Statistics

- **Doc files**: 6 markdown files + 6 corresponding HTML files
- **Total words across docs**: ~20,000+ words (well above 3000 minimum)
- **Prompt templates**: 6 complete, copy-paste ready
- **Test assertions**: 11 passing tests
- **HTML output**: Static site generated from all Markdown docs

## How to Run It

### Immediate Start (copy-paste commands)

```bash
# 1. Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# 2. Install a writing-friendly model
ollama pull llama3.1:8b

# 3. Clone this guide
git clone <this-repo-url>
cd local-ai-authors-workflow-guide

# 4. Make the writing prompt script executable
chmod +x ~/write-prompt.sh

# 5. Run the writing prompt helper
write-prompt outline "Science Fiction" "Ara" "a rogue pilot" "searching for a lost planet"

# 6. Run research
write-prompt research "your topic here"

# 7. Access the full prompt library
cat ~/.ollama-writing/prompt-libraries.md
```

### Verify the Guide Passes Tests

```bash
python3 -m pytest tests/test_guide.py -v
# All 11 tests should pass
```

### Generate Static HTML

All Markdown docs can be converted to static HTML:

```bash
pandoc README.md -s -o README.html --toc
for f in docs/*.md; do pandoc "$f" -s -o "${f%.md}.html" --toc; done
```

## Verification Results

### Tests: ALL 11 PASS

1. test_license_file_exists ✓
2. test_readme_exists_with_usage ✓
3. test_idea_md_has_verdict_build ✓
4. test_minimum_doc_content ✓
5. test_at_least_three_doc_files ✓
6. test_no_stubs_or_placeholders ✓
7. test_guide_covers_required_topics ✓
8. test_mit_license_copyright ✓
9. test_readme_credits_asdale ✓
10. test_git_initialized ✓
11. test_no_github_workflows ✓

### Content Quality Checks

- ✅ No `[TODO`, `[FIXME`, or `[PLACEHOLDER` strings found in any doc
- ✅ All 6 doc files cover required topics: outline generation, research shortcuts, text repurposing, citation management
- ✅ Total word count across docs exceeds 3000 (actual: ~20,000)
- ✅ README.md has Usage section with copy-paste commands (curl, git clone, etc.)
- ✅ LICENSE has exact copyright line: "Copyright (c) 2026 Asdale Dynamics, LLC"
- ✅ README credits "Asdale Dynamics, LLC"
- ✅ No `.github/workflows` directory exists
- ✅ Git initialized in project root

### HTML Generation

- ✅ README.html generated from README.md
- ✅ All 6 doc HTML files generated (setup.html, generation.html, research.html, repurposing.html, citation.html, prompt-libraries.html)

## Known Gaps

- **No GPU acceleration config**: Guide assumes CPU-mode Ollama is sufficient for starting; GPU setup notes are platform-specific and could be a future section
- **No actual model inference benchmarks**: Guide provides setup but not performance numbers (varies by hardware)
- **No Windows Subsystem for WSL2 step-by-step**: Windows users need WSL2; guide references it but doesn't walk through the full WSL2 install
- **No integration with external citation styles (APA/MLA)**: The markdown citation system is functional but could be extended to format bibliographies in specific styles
- **No sample manuscript file**: Guide shows how to cite, but no sample manuscript.md is included for the validate-citations.sh script to run against
- **No Docker or containerized Ollama setup**: All instructions assume native Ollama install; containerized deployment could be a future addition

## Who This Is For

Beginner and intermediate authors who want to use local LLMs for writing productivity without API costs or privacy concerns. Particularly suited for:

- Fiction writers building outlines and world-building research
- Nonfiction authors needing fact-checking and topic summarization
- Writing productivity enthusiasts collecting prompt libraries
- Authors who value privacy-first, zero-cost AI tools

## LLC Focus

Asdale Dynamics, LLC (formed Oct 2026, Indiana) focuses on beginner-friendly AI education, books, guides, and practical tools that can be published or sold. This guide is designed as a lead product for the LLC's portfolio — substantive enough to stand alone, yet modular enough to expand into workshops, courses, or printed companions.

---

**Built**: December 2026
**Author**: Dylan Asdale, RN turned AI author and founder of Asdale Dynamics, LLC
**License**: MIT — free for personal and commercial use with attribution
**Verdict**: BUILD — guide is complete, tested, and ready for use
