# Hardware and Software Setup for Local LLMs with Ollama

This guide walks you through setting up a local LLM writing studio with Ollama. No API keys, no data leaves your machine, and you can write offline anywhere.

## Why Local?

Cloud APIs are convenient but they send your manuscript text to remote servers. For authors concerned about privacy, intellectual property, or simply tired of monthly fees, local LLMs provide a free, private alternative. Ollama makes this surprisingly accessible.

## Minimum Hardware Requirements

| Use Case | RAM | GPU | Storage | OS |
|----------|-----|-----|---------|----|
| Tiny (poetry, outlines) | 8 GB | Integrated | 2 GB free | Windows 10+, macOS 10.15+, Linux |
| Standard (short stories, essays) | 16 GB | 4 GB VRAM (NVIDIA/AMD) | 5 GB free | Windows 10+, macOS 10.15+, Linux |
| Full (novel drafting, research) | 32 GB | 8 GB+ VRAM | 10 GB free | Linux (best support), macOS with Apple Silicon |

> **Note:** Apple Silicon Macs (M1/M2/M3) work beautifully with Ollama via the `ollama` binary — no NVIDIA drivers needed.

## Step 1: Install Ollama

### macOS / Linux

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Windows

Download the Windows installer from <https://ollama.com/download> and run it. Ollama on Windows requires WSL 2 (Windows Subsystem for Linux) for best performance.

## Step 2: Choose a Writing-Friendly Model

Ollama model catalog: <https://ollama.com/search>

For writing productivity, these models are recommended:

- **llama3.1:8b** — Best all-around (8 billion parameters, good instruction following)
- **phi3:3.8b** — Faster, works on 8 GB RAM, good for outlines and brainstorming
- **mistral:7b** — Balanced performance, good for research summarization

Install a model:

```bash
# Install the recommended 8B model for writing
ollama pull llama3.1:8b

# Or the lighter 3.8B model if you have 8-16 GB RAM
ollama pull phi3:3.8b
```

## Step 3: Verify Installation

```bash
ollama list
```

You should see your installed model(s). Run one:

```bash
ollama run llama3.1:8b "Write a one-sentence story opening about a detective who loses their keys."
```

## Step 4: Configure for Writing Workflows

Create a local directory for your writing prompts and configs:

```bash
mkdir -p ~/.ollama-writing
```

Download a small model for quick testing:

```bash
ollama pull phi3:3.8b
```

Test it:

```bash
ollama run phi3:3.8b "Create a book outline for a mystery novel about a missing heirloom."
```

## Platform-Specific Notes

### macOS Apple Silicon

Ollama runs natively on Apple Silicon. For best performance, ensure you're using the latest version of Ollama and macOS. Models will run via the GPU efficiently.

### Windows with WSL2

1. Install WSL: `wsl --install -d Ubuntu`
2. Install Ollama inside the Ubuntu terminal (see macOS/Linux steps above)
3. Use the Ollama UI or connect from PowerShell via `http://localhost:11434`

### Linux

Ollama supports most Linux distributions. If you have an NVIDIA GPU and want GPU acceleration:

```bash
# Install nvidia-driver (your distro's package manager)
# Then reinstall Ollama
curl -fsSL https://ollama.com/install.sh | sh
```

## Next Steps

After installation, you're ready for the guide's remaining sections. Move on to [Outline Generation](docs/generation.md) to learn how to use your local LLM for book outlines, structure, and brainstorming.