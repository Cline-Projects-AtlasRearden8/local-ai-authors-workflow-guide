# Outline Generation and Prompt Libraries

Your local LLM is installed. Now let's put it to work for writing productivity. This section covers outline generation, research shortcuts, and prompt libraries you can use immediately.

## Generating a Book Outline

The simplest way to start is with a structured prompt. Here's a copy-paste prompt that works with Llama 3.1, Phi-3, and Mistral:

```bash
ollama run llama3.1:8b "Create a detailed chapter-by-chapter outline for a [GENRE] novel titled '[TITLE]'. The story follows [PROTAGONIST], a [PROFESSION/PERSONALITY] who [CORE CONFLICT]. Include 3-act structure beats, chapter goals for each chapter, and one-sentence summaries. Write in a tone suitable for plot brainstorming, not prose style."
```

Replace the bracketed placeholders and run. You'll get a structured outline you can edit, expand, or use as a scaffold.

## Prompt Libraries for Writing Productivity

Keep a collection of prompts in `~/.ollama-writing/prompts/` for one-liner invocation. Here's a starter library:

### `outline_prompt.txt`

```
Create a [ACT] act outline for a [GENRE] novel. Protagonist: [NAME], a [AGE]-year-old [PROFESSION] with [FLAW]. Core conflict: [CONFLICT]. Include chapter beats, character arc milestones, and a hook for each chapter. Format as markdown with ## Chapter 1, ## Chapter 2, etc.
```

### `research_prompt.txt`

```
Summarize the key facts about [TOPIC] for a nonfiction book chapter. Focus on: (1) historical timeline, (2) major figures/contributions, (3) current consensus/debates, (4) practical implications for a general reader. Cite sources plausibly and mark which facts need verification. Keep under 400 words.
```

### `repurpose_prompt.txt`

```
Rewrite this [TARGET FORMAT] from the provided source text. Source: [TEXT]. Target format: [e.g., "social media thread", "email newsletter", "book blurb", "video script"]. Maintain the core message and key points. Adapt tone for the target format. Output only the rewritten text, no commentary.
```

## Quick-Start Prompt Commands

Save these in a shell script for instant access:

```bash
#!/bin/bash
# write-prompt.sh - Run a prompt from the library
PROMPT_FILE="$HOME/.ollama-writing/prompts/$1.txt"
if [ ! -f "$PROMPT_FILE" ]; then
  echo "Prompt not found: $1"
  echo "Available prompts: $(ls $HOME/.ollama-writing/prompts/ 2>/dev/null || echo 'none')"
  exit 1
fi
PROMPT=$(cat "$PROMPT_FILE")
# Use the first installed model as default; override with $2 if given
MODEL="${2:-llama3.1:8b}"
ollama run "$MODEL" "$PROMPT"
```

Make it executable:

```bash
chmod +x ~/write-prompt.sh
```

Then use it:

```bash
write-prompt outline
write-prompt research
write-prompt repurpose
```

## Testing Your Outline Generation

Let's verify the outline prompt works end-to-end:

```bash
write-prompt outline "Science Fiction" "Ara" "a rogue pilot" "searching for a lost planet"
```

Expected output: A markdown-formatted outline with chapters, acts, and beat notes.

## Privacy Note

All prompt processing stays on your machine. No text leaves your device. Your outlines, research summaries, and rewritten text are yours alone.

## Next Steps

Moving from outlines to drafts: [Text Repurposing](docs/repurposing.md) shows how to transform your outline into blog posts, social media, query letters, and more.