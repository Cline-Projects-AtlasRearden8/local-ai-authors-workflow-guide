# Prompt Libraries for Writing Productivity

All the prompts from this guide collected in one place for easy browsing, copying, and extension. Keep this file in `~/.ollama-writing/prompt-libraries.md` or split each prompt into its own `.txt` file in `~/.ollama-writing/prompts/`.

## How to Use This Library

1. **Copy** any prompt template into your `~/.ollama-writing/prompts/` directory
2. **Customize** the bracketed placeholders (`[THIS]` → your specific text)
3. **Run** with your `write-prompt.sh` script: `write-prompt prompt-name`
4. **Iterate** — adjust the prompt if the output isn't quite right

## Complete Prompt Collection

### `outline_prompt.txt` — Book Outline Generation

```
Create a detailed chapter-by-chapter outline for a [GENRE] novel titled "[TITLE]". The story follows [PROTAGONIST], a [AGE]-year-old [PROFESSION/ROLE] with [KEY FLAW OR MOTIVATION]. Core conflict: [CONCISE CONFLICT DESCRIPTION]. Include:
- 3-act structure beats mapped to chapter milestones
- One-sentence summary for each chapter
- Chapter-specific goals that advance the overall arc
- One major plot twist per act

Format the output as markdown with `## Chapter 1`, `## Chapter 2`, etc. Each chapter summary should be 1-2 sentences. Write in a brainstorming tone, not prose style.
```

### `research_prompt.txt` — Research Acceleration

```
Investigate [TOPIC] for a writing project. Provide:
1. A 3-paragraph overview suitable for a general reader
2. 3-5 specific facts or statistics, with source placeholders marked as [[SOURCE NEEDED]]
3. 2-3 common misconceptions to avoid
4. Practical implications or applications for a story or book chapter

Total output: under 500 words. Format as markdown with sections: Overview, Key Facts, Misconceptions, Implications.
```

### `twitter_thread_prompt.txt` — Social Media Adaptation

```
Turn this text into a Twitter thread (max 7 tweets). Extract the most punchiness, conflict, and emotional moments. Each tweet must be under 280 characters. Include 1-2 relevant hashtags per tweet. Output only the tweets, one per line, numbered 1-7. No commentary.

Text to adapt:
[SOURCE TEXT]
```

### `query_letter_prompt.txt` — Agent Query Generation

```
Write a query letter to a literary agent for [TITLE]. Include:
1. A hook that captures the unique premise in one sentence
2. A brief author bio: [AUTHOR NAME] is a [PROFESSION] based in [CITY], with previous publication in [PUBLICATIONS IF ANY]
3. A 2-3 paragraph synopsis focusing on conflict, stakes, and what makes this project unique
4. A professional closing thank-you

Keep total letter under 400 words. Use a warm but professional tone. No genre clichés (no "heart-pounding thriller" unless it actually is).

Manuscript premise: [PREMISE]
Main conflict: [CONFLICT]
Target agent type: [e.g., "literary fiction", "representation for debut authors"]
```

### `blog_post_prompt.txt` — Blog Adaptation

```
Convert this chapter content into a blog post of 800-1000 words. The post should:
1. Start with an engaging hook related to the chapter's core theme
2. Use subheadings that match the chapter's structure
3. Include a call-to-action or concluding reflection
4. Be written in an accessible, friendly tone for a general audience
5. Omit any copyrighted material; replace with original descriptions

Output in markdown format. Chapter title: [TARGET TITLE]. Key points to include: [3-5 BULLET POINTS]. Target audience: [e.g., "aspiring writers", "tech professionals"].

Chapter outline:
[CHAPTER OUTLINE OR SUMMARY]
```

### `blurb_prompt.txt` — Back-Cover Blurb

```
Write a book blurb (back-cover copy) under 200 words. It must:
1. Introduce the protagonist and their primary goal
2. Establish the central conflict without spoilers
3. Create curiosity and desire to read more
4. End with a punchy line that captures the book's unique value
5. No chapter summaries or cliffhangers

Protagonist: [NAME], a [DESCRIPTION]
Genre: [GENRE]
Unique selling point: [WHAT MAKES THIS BOOK DIFFERENT FROM OTHERS IN THE GENRE]
Tone: [e.g., "darkly humorous", "hopeful", "tense thriller"]
```

## Prompt Management Tips

### Keep Prompts Version-Controlled

If you use git for your writing projects, keep your prompt library in a `writing-prompts/` directory:

```bash
cd your-writing-project
git init
mkdir -p writing-prompts
cp ~/.ollama-writing/prompts/* writing-prompts/
git add writing-prompts/
git commit -m "Initial prompt library import"
```

### Mix and Match

Combine elements from different prompts. For example, use the `outline_prompt.txt` structure but with `research_prompt.txt`'s format requirements. The templates are starting points, not strict formats.

### Prompt Debugging

If an LLM output isn't useful:

1. **Shorten the prompt** — Remove some requirements
2. **Add examples** — Include "Output format:" followed by a sample
3. **Change the ordering** — Put the most important instructions first
4. **Specify the output format more precisely** — "Output as JSON with fields:..., "Output as markdown with headings..."

### Example: Enhanced Outline Prompt with Format Spec

```markdown
Create a book outline using this exact markdown format. Start with a title header `# [TITLE]`. Then add `## Act I`, `## Act II`, `## Act III`. Under each act, list chapters as `### Chapter N: [CHAPTER TITLE]` followed by a one-sentence goal. After the acts, add a `## Plot Twists` section with 3 bullet points. No prose. Just markdown structure.

Protagonist: [NAME] wants [GOAL] but [OBSTACLE].
Genre: [GENRE]
Target length: [CHAPTER COUNT] chapters.
```