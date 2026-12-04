# Text Repurposing Workflows

Your outline is solid, your research is bookmarked. Now let's multiply your content's reach. Text repurposing means taking one piece of writing and adapting it for different formats and audiences. One outline → blog post, query letter, Twitter thread, book blurb, and more.

## The Repurposing Mindset

Don't write new content from scratch each time. Adapt what you already have. Your local LLM is the adapter.

### Core Principle: Same Message, Different Container

Your outline, research summary, or draft exists in one "container" (e.g., a 2000-word chapter). The LLM helps you extract the essence and recast it into another container (e.g., a 280-character Twitter thread).

## Copy-Paste Prompt Templates

Save these in `~/.ollama-writing/prompts/`.

### `twitter_thread_prompt.txt`

```
Turn this book chapter excerpt into a Twitter thread (up to 7 tweets). Extract the most punchiness, conflict, and emotional moments. Each tweet must be under 280 characters. Include 1-2 relevant hashtags per tweet. Output only the tweets, one per line, numbered 1-7. No commentary.

Source text:
[TEXT]
```

### `query_letter_prompt.txt`

```
Write a query letter to a literary agent for this book project. Include: (1) a hook that captures the unique premise in one sentence, (2) a brief bio of the author (placeholder: [AUTHOR NAME] wrote [PREVIOUS PUBLICATIONS] and is based in [CITY]), (3) a 2-3 paragraph synopsis of the manuscript focusing on conflict and stakes, and (4) a closing thank-you. Keep the letter under 400 words. Use a professional but warm tone.

Book title: [TITLE]
Genre: [GENRE]
Core premise: [PREMISE]
Main conflict: [CONFLICT]
Target agents: [AGENT TYPE, e.g., "literary fiction agents representing debut authors"]
```

### `blog_post_prompt.txt`

```
Convert this chapter outline into a blog post of 800-1000 words. The post should: (1) start with an engaging hook related to the chapter's core theme, (2) use subheadings that match the chapter's structure, (3) include a call-to-action or concluding reflection, (4) be written in an accessible, friendly tone suitable for a general audience, (5) omit copyrighted material and replace with placeholder descriptions. Output in markdown format.

Chapter title: [TITLE]
Key points: [3-5 BULLET POINTS]
Target audience: [e.g., "aspiring writers", "tech-curious professionals"]
```

### `blurb_prompt.txt`

```
Write a book blurb (back-cover copy) for this manuscript. It must: (1) be under 200 words, (2) introduce the protagonist and their goal, (3) establish the central conflict without spoilers, (4) create curiosity and desire to read more, (5) end with a punchy line that captures the book's unique value. No cliffhangers, no chapter summaries. Just compelling sales copy.

Protagonist: [NAME], a [PROFESSION/PHRASE]
Genre: [GENRE]
Unique selling point: [WHAT MAKES THIS BOOK DIFFERENT]
Tone: [e.g., "darkly humorous", "hopeful", "tense thriller"]