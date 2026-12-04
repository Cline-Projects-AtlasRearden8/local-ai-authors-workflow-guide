# Research Shortcuts with Local LLMs

Writing often requires research — fact-checking, historical details, background context. Instead of spending hours deep-diving into Wikipedia rabbit holes, use your local LLM as a research accelerator. This section shows how.

## AI-Powered Fact Retrieval

Your local LPM (Large Probabilistic Model) can surface facts quickly, but always verify. Here's the pattern:

```bash
write-prompt research "quantum computing history" | head -80
```

Typical output structure (from the research prompt template):

1. **Timeline** — Key dates from invention to mainstream adoption
2. **Major Figures** — Who contributed what, and when
3. **Current Consensus** — What experts agree on today
4. **Practical Implications** — Why this matters for a general reader
5. **Verification Flags** — Facts marked "check source"

> **Important:** Treat the LLM's output as a first-pass draft. Verify any fact that appears in your final manuscript using primary sources. The LLM helps you find direction faster, not as a primary source.

## Research Workflow for Nonfiction

1. **Define your research question** — Be specific. Instead of "climate change," try "effects of permafrost melt on Arctic infrastructure by 2050."

2. **Run the research prompt** — Use the `write-prompt research` command with your topic.

3. **Extract and organize** — Pull out the 3-5 most useful facts, quotes, or statistics.

4. **Verify** — Search the web or your sources for confirmation.

5. **Cite as you go** — Add placeholder citations so you can replace them with real sources later.

### Example: Researching a Medieval Setting

```bash
write-prompt research "medieval peasant daily life 13th century" | head -60
```

Sample output you might see:

```
Timeline: Peasant life in 13th-century Europe was governed by the agricultural calendar, with major festivals including Christmas, Easter, and local saint days.

Major Figures: Not applicable — most peasants were illiterate and left no personal records. Historical records come from manor court rolls and church registries.

Current Consensus: A typical peasant family lived in a one- or two-room wattle-and-daub house, kept livestock in a shared barn, and worked the lord's land for 2-3 days per week in addition to their own subsistence plots.

Practical Implications: Understanding daily rhythms (dawn-to-dusk work, seasonal festivals) helps create authentic character behavior and plot constraints.

Verification: Check British Museum records on 13th-century peasant housing and Domesday Book entries for landholding patterns.
```

## Research Workflow for Fiction

Fiction writers can use local LLMs to:

- Generate culture and naming conventions for fantasy worlds
- Research period-accurate weapons, clothing, or technology
- Create fictional but plausible scientific explanations (soft sci-fi)
- Brainstorm plot holes or inconsistencies in your own timeline

### Example: Fantasy World-Building

```bash
write-prompt research "unique magic system with price" | head -50
```

Output might include:

- Magic that requires a physical sacrifice each time it's used
- A cost that scales with power (more power = greater price)
- Social hierarchies based on who can afford the "price"
- Limitations that create dramatic tension

## Canned Research Prompts

Add these to `~/.ollama-writing/prompts/research_prompt.txt`:

```
Investigate [TOPIC] for a writing project. Provide: (1) a 3-paragraph overview suitable for a general reader, (2) 3-5 specific facts or statistics with source placeholders, (3) 2-3 common misconceptions to avoid, (4) practical applications or implications for a story or book chapter. Keep total output under 500 words. Format as markdown with sections: Overview, Key Facts, Misconceptions, Implications.
```

## Privacy and Fact-Checking

Everything stays on your machine. No research queries leak to third parties. However:

- LLMs can confidently hallucinate facts
- Always verify quotes, statistics, and historical claims
- Use the LLM to find direction, not as a certified source
- Mark uncertain facts with `[[NEEDS VERIFICATION]]` in your draft

## Next Steps

Now that you've researched, let's turn that material into other formats. [Text Repurposing](docs/repurposing.md) shows how to transform research and outlines into blog posts, query letters, social media threads, and more.