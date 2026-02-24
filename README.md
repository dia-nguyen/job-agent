# Job Application Agent

Agentic workflow for parsing job listings, generating tailored resumes & cover letters, and producing ATS-ready PDFs — powered by AI coding assistants (GitHub Copilot, Cursor, etc.).

## Sample Output

See the generated sample resume: [Markdown](examples/sample-resume.md) 
<img width="816" height="1051" alt="image" src="https://github.com/user-attachments/assets/6675f78e-9003-4120-9816-9d785717c0fe" />

## Architecture

```
You (paste job URL) → Agent parses listing → Reads your profile + vault → Generates MD → You review → PDF generated
```

### How It Works

The agent reads two files to understand what to do and who you are:

- **`AGENT.md`** — The generic workflow engine (steps, rules, formatting, error handling)
- **`profile.md`** — Your personal config (name, vault paths, work history, tone preferences)

Your profile stays local via `.gitignore` — all personal data stays on your machine.

### Directories

| Directory      | Purpose                                                            |
| -------------- | ------------------------------------------------------------------ |
| Obsidian vault | Content — master resume, stories, tracker, generated cover letters |
| `job-agent/`   | Tooling — agent prompts, PDF scripts, CSS templates                |

### Tools Used

| Tool                | Purpose                             |
| ------------------- | ----------------------------------- |
| `fetch_webpage`     | Scrape job listing from URL         |
| `pandoc` + CSS      | MD → ATS-friendly PDF               |
| Chrome DevTools MCP | Fallback scraper for JS-heavy pages |
| VS Code file tools  | Read/write MD files in vault        |

## Setup

```bash
# 1. Install dependencies
brew install pandoc
brew install wkhtmltopdf
# Or: pip3 install weasyprint

# 2. Create your personal profile
cp profile.example.md profile.md
# Edit profile.md with your details (name, vault paths, work history)
```

## Usage

1. Open the workspace: `job-agent.code-workspace`
2. Paste a job listing URL in Copilot chat
3. Agent parses, generates resume + cover letter in MD
4. Review in Obsidian, request changes or approve
5. Say "generate PDF" to produce ATS-ready documents

## File Structure

```
job-agent/
├── AGENT.md                    # Agent workflow (generic, committed)
├── profile.md                  # Your personal config (gitignored)
├── profile.example.md          # Template for profile.md (committed)
├── examples/
│   ├── sample-resume.md        # Sample resume (fictitious)
│   └── sample-resume.pdf       # Generated PDF output
├── scripts/
│   ├── generate-pdf.sh         # MD → PDF wrapper script
│   └── md-to-html.py           # Resume MD → HTML preprocessor
├── templates/
│   ├── resume.css              # ATS-friendly resume PDF styling
│   └── cover-letter.css        # Cover letter PDF styling
├── job-agent.code-workspace    # Multi-root workspace (vault + tooling)
└── README.md
```

## Vault Structure

The agent expects these files in your Obsidian vault (paths configured in `profile.md`):

| File                      | Purpose                                                         |
| ------------------------- | --------------------------------------------------------------- |
| **Master Resume**         | Base resume template tailored per application                   |
| **Voice & Style Guide**   | Distilled writing voice, tone rules, and signature patterns     |
| **Accomplishments Index** | Key achievements indexed by theme with metrics + keyword lookup |
| **Skills Inventory**      | Technical skills + gap tracking                                 |
| **Application Tracker**   | Table tracking all applications and their status                |
| **Kanban Board**          | Task board for job search workflow                              |

> See the [AGENT.md](AGENT.md) workflow for how these files are used in each step.

## Customization

- **PDF styling** — Edit `templates/resume.css` and `templates/cover-letter.css`
- **Fonts** — Add custom fonts to `fonts/` and reference in CSS
- **Workflow** — Modify steps in `AGENT.md` to match your process
- **Vault structure** — Update paths in `profile.md` to match your Obsidian layout
