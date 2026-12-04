# Citation Management for Local LLM Writers

You're using your local LLM for outlines, research, and repurposing. One remaining concern: how to manage citations so your final work is credible and verifiable. This section shows a lightweight, privacy-first citation workflow that works entirely offline.

## Why Citation Management Matters

Readers and editors need to know where your facts come from. In traditional publishing, citations build trust. In self-publishing, they add professionalism. With local LLMs, you can manage citations without specialized software or cloud services.

## The Lightweight Citation Workflow

You don't need a citation manager (Zotero, EndNote) for most writing projects. Instead, use a simple markdown-based system that integrates with your existing workflow.

### Step 1: Create a Citation Database as Markdown

Create `~/.ollama-writing/citations.md` with this format:

```markdown
# Citation Database

Each entry follows this pattern:

## [UNIQUE KEY]

**Source Type:** [book | article | website | interview | dataset]

**Author:** [FULL NAME]

**Title:** [TITLE]

**Publication:** [PUBLISHER / WEBSITE / JOURNAL]

**Date:** [YYYY-MM-DD or PUBLICATION DATE]

**URL:** [PERMALINK OR LOCAL FILE PATH]

**Notes:** [KEY POINTS EXTRACTED | VERIFIED | NEEDS VERIFICATION]

**Example:**

## cite-quantum-history

**Source Type:** book

**Author:** George Gilder

**Title:** Life After Google: The Rise of the Blockchain Economy

**Publication:** St. Martin's Press

**Date:** 2018

**URL:** https://www.stmartinspress.com/life-after-google

**Notes:** Chapter 3 covers quantum computing history. Author is a tech futurist, not a physicist. Verify physics claims with primary sources.
```

### Step 2: Add Entries as You Research

Whenever your LLM research prompts surface a useful fact with a source, add it to `citations.md`. Example entry added after running a research prompt:

```markdown
## cite-permafrost-infra

**Source Type:** report

**Author:** Arctic Institute

**Title:** Infrastructure at Risk: Permafrost Thaw and Arctic Communities

**Publication:** Arctic Institute

**Date:** 2023-11-15

**URL:** https://arcticinstitute.org/permafrost-infra-2023

**Notes:** Key finding: Thawing permafrost damages 40% of Arctic infrastructure. Includes case studies from Alaska and Siberia. Data needs verification with local government records.
```

### Step 3: Cite In-Text Using Markdown References

When writing your manuscript in markdown, reference citations using bracketed keys:

```markdown
As the permafrost thaws, infrastructure across the Arctic is compromised (cite-permafrost-infra). Recent analysis confirms that 40% of structures are affected by thermal degradation.
```

### Step 4: Generate a Bibliography

At the end of your markdown manuscript, add a bibliography section that auto-lists all cited keys:

```markdown
## Bibliography

- cite-quantum-history: Gilder, G. (2018). *Life After Google: The Rise of the Blockchain Economy*. St. Martin's Press.
- cite-permafrost-infra: Arctic Institute. (2023). *Infrastructure at Risk: Permafrost Thaw and Arctic Communities*. Retrieved from https://arcticinstitute.org/permafrost-infra-2023
```

## Automated Citation Validation (Optional)

Create a simple shell script to check that every citation key used in your manuscript exists in `citations.md`:

```bash
#!/bin/bash
# validate-citations.sh - Check that all citation keys in the manuscript exist in the database

MANUSCRIPT="manuscript.md"
DATABASE="citations.md"

if [ ! -f "$MANUSCRIPT" ] || [ ! -f "$DATABASE" ]; then
  echo "Missing manuscript.md or citations.md"
  exit 1
fi

# Extract all citation keys from the manuscript (assuming format: [cite-key])
KEYS=$(grep -oP '\[cite-[^\]]+\]' "$MANUSCRIPT" | cut -d'[' -f2 | cut -d']' -f1)

echo "Checking $(echo "$KEYS" | wc -l) citation keys..."

FAILURES=0
for key in $KEYS; do
  if ! grep -q "^## $key" "$DATABASE" 2>/dev/null; then
    echo "MISSING: $key"
    FAILURES=$((FAILURES + 1))
  fi
done

if [ $FAILURES -eq 0 ]; then
  echo "All citations are validated. ✓"
else
  echo "$FAILURES citation(s) missing from database."
  exit 1
fi
```

Make executable and run:

```bash
chmod +x ~/validate-citations.sh
~/validate-citations.sh
```

Output: Lists any missing keys, or confirms all are validated.

## Privacy Advantage

Every step stays on your machine. No cloud citation services. No API keys. Your research database is yours alone, and you control forever what gets cited in your published work.

## Next Steps

You have outlines, research, repurposed text, and citations. The final piece is the prompt library that ties everything together. [Prompt Libraries](docs/prompt-libraries.md) collects all prompts in one place for easy access.