# Local AI Authors Workflow Guide

A substantive beginner manual for authors setting up local LLMs with Ollama for writing productivity. Guide to outline generation, research shortcuts, text repurposing, and citation management. Step-by-step hardware/software setup, prompt libraries, privacy-first workflows, and sample prompts. No API keys required.

**Credits: Asdale Dynamics, LLC**

---

## Table of Contents

1. [Hardware & Software Setup](docs/setup.md)
2. [Outline Generation](docs/generation.md)
3. [Research Shortcuts](docs/research.md)
4. [Text Repurposing](docs/repurposing.md)
5. [Citation Management](docs/citation.md)
6. [Prompt Libraries](docs/prompt-libraries.md)

---

## Usage

Copy-paste these commands to get started:

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Install a writing-friendly model
ollama pull llama3.1:8b

# Clone this guide
git clone https://github.com/dylanasdale/local-ai-authors-workflow-guide.git
cd local-ai-authors-workflow-guide

# Make the writing prompt script executable
chmod +x ~/write-prompt.sh
```

## What This Guide Covers

- **Privacy-first local LLMs** with zero API key requirements — everything stays on your machine
- **Prompt libraries** for outline generation, research, text repurposing, and citation management
- **Citation management workflows** built for authors, using lightweight markdown-based databases
- **Hardware requirements** for different budget levels (tiny/standard/full setups)
- **Windows, macOS, and Linux** setup instructions including WSL2 for Windows
- **Sample prompts** you can copy and customize immediately

---

## Quick Start (5-Minute Installation)

```bash
# 1. Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# 2. Install a writing-friendly model
# Recommended: 8B model for best all-around performance
ollama pull llama3.1:8b
# lighter alternative if you have 8-16 GB RAM
ollama pull phi3:3.8b

# 3. Verify installation
ollama list

# 4. Test your setup
ollama run llama3.1:8b "Write a one-sentence story opening about a detective who loses their keys."

# 5. Create your writing config directory
mkdir -p ~/.ollama-writing

# You're ready to start using the guide!
```

## Getting Started with Writing Workflows

### Outline Generation

Generate book outlines instantly with structured prompts:

```bash
write-prompt outline "Science Fiction" "Ara" "a rogue pilot" "searching for a lost planet"
```

### Research

Use your local LLM as a research accelerator:

```bash
write-prompt research "your topic here"
```

### Text Repurposing

Adapt your writing for multiple formats:

```bash
write-prompt repurpose
```

### Citation Management

Manage offline citations with a markdown database:

- Add entries to `~/.ollama-writing/citations.md`
- Reference citations in your manuscript: `[cite-key]`
- Generate bibliography at the end of your manuscript
- Validate all citations with `validate-citations.sh`

### Prompt Libraries

Keep a collection of prompts in `~/.ollama-writing/prompts/` for one-liner invocation. The guide includes 6 complete prompt templates for outline generation, research acceleration, Twitter threads, query letters, blog posts, and back-cover blurbs.

---

## Hardware & Software Setup

See [docs/setup.md](docs/setup.md) for detailed step-by-step instructions covering:

- Minimum hardware requirements by use case (poetry, short stories, novel drafting)
- Ollama installation on macOS, Linux, and Windows (including WSL2)
- Model selection and verification
- Platform-specific notes for Apple Silicon and NVIDIA GPUs

## Outline Generation & Prompt Libraries

See [docs/generation.md](docs/generation.md) for:

- Copy-paste prompt templates for book outlines and chapter frameworks
- 6 reusable prompt templates with customization tips
- Quick-start `write-prompt.sh` script for instant prompt access
- Testing your outline generation end-to-end

## Research Shortcuts

See [docs/research.md](docs/research.md) for:

- AI-powered fact retrieval using your local LLM
- Research workflows for nonfiction and fiction writing
- Canned research prompts and verification guidelines
- Privacy-first fact-checking practices

## Text Repurposing Workflows

See [docs/repurposing.md](docs/repurposing.md) for:

- Adapting one piece of writing for multiple formats (Twitter threads, query letters, blog posts, book blurbs)
- Copy-paste prompt templates for each format
- The core principle: same message, different container

## Citation Management

See [docs/citation.md](docs/citation.md) for:

- Lightweight markdown-based citation database system
- In-text reference format using bracketed keys
- Automatic bibliography generation
- Optional citation validation script
- Privacy advantage: everything stays on your machine

## Prompt Libraries

See [docs/prompt-libraries.md](docs/prompt-libraries.md) for:

- Complete collection of 6 reusable prompt templates
- How to use, customize, and version-control your prompt library
- Prompt debugging tips and examples
- Mix-and-match combinations across template types

---

## Privacy-First Philosophy

This guide is built on the principle that authors' work — especially manuscripts-in-progress — should never require sending data to third-party cloud APIs. All LLMs run locally via Ollama. No API keys. No data leaves your machine. Your outlines, research, and drafts are yours alone.

---

## License

Copyright (c) 2026 Asdale Dynamics, LLC

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.