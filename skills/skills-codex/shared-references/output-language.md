# Output Language Protocol

## Language Detection

Determine the output language using this priority:
1. Check `AGENTS.md` for a `language:` field in `## Pipeline Status` — if `language: zh` or `language: cn`, output in Chinese
2. If the user's most recent message is in Chinese, output in Chinese
3. Default: English

## What to Localize

- Section headings and labels
- Descriptions, analysis, commentary, recommendations
- Template boilerplate text
- Status messages and warnings

## What NOT to Localize

- Code, shell commands, file paths, directory names
- Paper titles, author names, venue names, BibTeX entries
- Technical terms with no standard Chinese translation (keep English, optionally annotate: "attention mechanism (注意力机制)")
- LaTeX content — paper-writing workflow always outputs English for venue submission
- JSON state files — keys and structure remain English
- **Machine-parsed markers** — never localize the following, regardless of language setting:
  - Markdown frontmatter keys (e.g., `outcome:`, `node_id:`, `title:`, `type:`)
  - Research Wiki schema fields parsed by `tools/research_wiki.py` (e.g., `outcome: negative`, `outcome: positive`, `node_id:`)
  - `MANIFEST.md` column headers and table structure
  - Any field that downstream tools or scripts read programmatically

## Skill-Specific Rules

| Skill | Language Support | Notes |
|-------|-----------------|-------|
| /aris-idea-creator | Full | IDEA_REPORT.md follows language setting |
| /aris-idea-discovery | Full | Inherits from sub-skills |
| /aris-analyze-results | Full | Result analysis follows language setting |
| /aris-auto-review-loop | Partial | AUTO_REVIEW.md follows setting; reviewer prompts stay English |
| /aris-experiment-plan | Full | EXPERIMENT_PLAN.md follows setting |
| /aris-experiment-bridge | Full | EXPERIMENT_RESULTS.md follows setting |
| /aris-research-refine | Full | FINAL_PROPOSAL.md follows setting |
| /aris-research-refine-pipeline | Full | PIPELINE_SUMMARY.md follows setting |
| /aris-research-pipeline | Full | Inherits from sub-skills |
| /aris-result-to-claim | Full | Claim descriptions follow setting |
| /aris-paper-writing | Skip | Always English LaTeX for submission |
| /aris-paper-write | Skip | Always English LaTeX |
