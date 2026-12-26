<div align="center">
  <img src="docs/assets/hero-banner.svg" alt="Academic Agent Skills: step-by-step research skills for AI coding assistants" width="100%" />

  <br /><br />

  <a href="https://github.com/aliakarma/academic-agent-skills/actions/workflows/validate.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/aliakarma/academic-agent-skills/validate.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=Validate%20CI" alt="Validate CI Status" />
  </a>
  <a href="CHANGELOG.md">
    <img src="https://img.shields.io/badge/Version-1.3.0-22D3EE?style=for-the-badge&logo=semanticrelease&logoColor=white" alt="Version 1.3.0" />
  </a>
  <a href="docs/SKILLS_CATALOG.md">
    <img src="https://img.shields.io/badge/Skills-28%20in%208%20groups-10B981?style=for-the-badge&logo=bookstack&logoColor=white" alt="28 skills in 8 groups" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-A78BFA?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="MIT License" />
  </a>

  <p>
    <a href="#start">Start here</a> •
    <a href="#example">Example</a> •
    <a href="#skills">All skills</a> •
    <a href="#paper-cycle">From idea to paper</a> •
    <a href="#needs">What you need</a> •
    <a href="#safety">Your files and data</a> •
    <a href="#help">Help</a>
  </p>
</div>

**Academic Agent Skills helps you write, check, and submit research papers with an AI assistant.** You ask in plain
language, for example "check every reference in references.bib". The assistant follows a fixed set of steps and gives
you files you can open and check.

It works on the papers and code on your computer, in LaTeX and often in Word. It is made for students, researchers, and
research engineers. It is free under the MIT License.

> **What is a skill?** A skill is a folder of instructions and small scripts that teaches an AI assistant to do one job
> well. This collection has **28 skills**. You need an assistant that can read files on your computer, such as Claude
> Code, Codex, Cursor, or Antigravity.

<a id="start"></a>
## Start here

**1. Install.** Choose one way.

*You use Claude Code.* Type these two lines inside Claude Code, then restart it:

```text
/plugin marketplace add aliakarma/academic-agent-skills
/plugin install academic-agent-skills@academic-agent-skills
```

*You use another assistant.* Install [Node.js](https://nodejs.org), open a terminal in your project folder, and run:

```bash
npx skills add aliakarma/academic-agent-skills --skill '*' --agent codex --yes
```

Change `codex` to `cursor`, `antigravity`, `gemini-cli`, `github-copilot`, or `opencode` if you use one of those.

**2. Open your assistant in the folder that holds your paper.**

**3. Ask.** Try one of these:

```text
Check every reference in references.bib
```

```text
Review my paper main.tex
```

```text
I have a draft and reviews from a journal. What should I do first?
```

> [!TIP]
> The assistant chooses the skill for you, but it sometimes misses one. To be sure, name the skill: "Use
> `reference-verify` to check references.bib". In Claude Code you can also type `/` and pick it from the list.

**Want only a few skills?** See [starter sets](#starter-sets).
**Something went wrong?** See [Help](#help).

<a id="example"></a>
## See an example

We wrote a short made-up paper, planted seven errors in it, and typed `/math-audit main.tex`. Here are three of the
problems in the report, shortened:

> - **Critical:** the abstract says the error fell by 58%. The data give 52.8%.
> - **High:** the paper says it reports all 20 runs, but the script drops two failed runs.
> - **High:** Theorem 1 needs uncorrelated readings, and the paper does not say so.

We ran it twice. The first run found all seven errors, but it described web searches that it had not done. We corrected
the skill, and the second run looked the references up but missed one error. So use the report as a list of things to
check, not as proof. [See the paper, both reports, and what went wrong](examples/README.md).

<a id="skills"></a>
## All skills

Find your task, then type the example with your own file names. `<paste it>` is a place for your own text. The
[skills catalog](docs/SKILLS_CATALOG.md) also says what you get, what changes in your files, and what each skill needs.

<!-- catalog:start -->
**Workflow and Routing**

| Skill | Use it to | Type this |
|---|---|---|
| [`research-workflow-map`](skills/research-workflow-map/SKILL.md) | Find out which skill to use, and in what order | `I have a draft and reviews from a journal. What should I do first?` |

**Research Discovery and Literature**

| Skill | Use it to | Type this |
|---|---|---|
| [`finding-gap`](skills/finding-gap/SKILL.md) | Find a research gap, or test whether your idea fills one | `Here is my title and abstract. Is this a real research gap? <paste it>` |
| [`literature-review`](skills/literature-review/SKILL.md) | Review the literature around a draft paper | `Do a literature review for main.tex` |

**Manuscript Development**

| Skill | Use it to | Type this |
|---|---|---|
| [`idea-to-paper`](skills/idea-to-paper/SKILL.md) | Write a first draft from an idea | `Write a paper from this title and abstract: <paste it>` |
| [`journal-cover-letter`](skills/journal-cover-letter/SKILL.md) | Write a cover letter for a journal | `Write a cover letter to submit main.tex to IEEE Access` |
| [`paper-format-converter`](skills/paper-format-converter/SKILL.md) | Move a paper to another journal's template | `/paper-format-converter IEEE Transactions on Smart Grid` |
| [`universal-manuscript-polish`](skills/universal-manuscript-polish/SKILL.md) | Polish a finished paper before you submit it | `Polish main.tex for submission` |

**Academic Writing Quality**

| Skill | Use it to | Type this |
|---|---|---|
| [`audit-paper`](skills/audit-paper/SKILL.md) | Find every writing problem without changing the paper | `Do a writing audit of main.tex` |
| [`clean-user-facing-text`](skills/clean-user-facing-text/SKILL.md) | Remove hidden characters and tidy finished text | `Check final.md for hidden characters and clean it` |
| [`repair-paper`](skills/repair-paper/SKILL.md) | Fix the issues that the audits found | `Fix every issue in audit.md` |
| [`text-humanizer`](skills/text-humanizer/SKILL.md) | Make your writing clear, specific, and natural | `Revise this abstract so it is clear and specific: <paste it>` |

**Peer Review and Revision**

| Skill | Use it to | Type this |
|---|---|---|
| [`highlighted-pdf-from-reviews`](skills/highlighted-pdf-from-reviews/SKILL.md) | Show the editor what changed | `Make a highlighted version of my revised paper, tagged by reviewer comment` |
| [`manuscript-revision`](skills/manuscript-revision/SKILL.md) | Revise a paper after reviews | `Address the reviewer comments in reviews.md` |
| [`peer-review`](skills/peer-review/SKILL.md) | Get a simulated review before the real one | `Review my paper main.tex` |
| [`response-to-reviewer`](skills/response-to-reviewer/SKILL.md) | Write or check the response letter | `Draft the response to reviewers from reviews.md and the revised main.tex` |

**Research Quality Assurance**

| Skill | Use it to | Type this |
|---|---|---|
| [`math-audit`](skills/math-audit/SKILL.md) | Check the proofs, equations, and numbers in a paper | `/math-audit main.tex` |
| [`math-fix`](skills/math-fix/SKILL.md) | Fix the problems that `math-audit` found | `/math-fix` |
| [`math-lean`](skills/math-lean/SKILL.md) | Prove key theorems by computer in Lean 4 | `/math-lean` |
| [`reference-verify`](skills/reference-verify/SKILL.md) | Check that references are real and correct | `Check every reference in references.bib` |
| [`repo-forensic-audit`](skills/repo-forensic-audit/SKILL.md) | Check research code for hidden problems | `Audit this repository for reproducibility problems` |
| [`research-auditor`](skills/research-auditor/SKILL.md) | Find out whether the research is ready to submit | `Is this project ready for a Q1 journal?` |

**Figures, Slides and Explainers**

| Skill | Use it to | Type this |
|---|---|---|
| [`asd-ste100`](skills/asd-ste100/SKILL.md) | Explain a paper or codebase in very simple English | `/asd-ste100 Explain main.tex` |
| [`figure-rebuild`](skills/figure-rebuild/SKILL.md) | Turn an image into a sharp LaTeX figure | `Rebuild figure2.png as TikZ with selectable text` |
| [`nanobanana-prompt-generator`](skills/nanobanana-prompt-generator/SKILL.md) | Get image prompts for redrawing your diagrams | `Write image prompts for my TikZ diagrams` |
| [`paper-to-pptx`](skills/paper-to-pptx/SKILL.md) | Make a slide deck from a paper | `Make slides from main.tex` |

**Research Engineering and Repositories**

| Skill | Use it to | Type this |
|---|---|---|
| [`paper-to-project-report`](skills/paper-to-project-report/SKILL.md) | Turn a paper into a plan for the code | `Turn main.tex into an implementation plan` |
| [`project-report-to-github`](skills/project-report-to-github/SKILL.md) | Build the code repository from that plan | `Build the code repository from PROJECT_REPORT.md` |
| [`readme-improvement`](skills/readme-improvement/SKILL.md) | Rewrite a repository's README | `Improve the README of this repository` |

<!-- catalog:end -->

Five skills start only when you type their command: `/math-audit`, `/math-fix`, `/math-lean`,
`/paper-format-converter`, and `/asd-ste100`. If you installed the Claude Code plugin, the full form is
`/academic-agent-skills:math-audit`.

<a id="paper-cycle"></a>
## From idea to submitted paper

The skills also work as a chain of 14 steps. Start at the step that fits what you already have. Each skill tells you
which one comes next.

<div align="center">
  <img src="docs/assets/paper-cycle-pipeline.gif" alt="The 14 steps in four phases: gap and draft, code and review, figures and audit, finish and submit" width="100%" />
</div>

| Phase | Steps | What happens |
|---|---|---|
| 1. Gap and draft | 1 to 3 | Find a real research gap, write the first draft, and add checked literature |
| 2. Code and review | 4 to 7 | Plan and build the code, get a simulated review, and revise |
| 3. Figures and audit | 8 to 10 | Redraw the diagrams, find every weakness, and fix it |
| 4. Finish and submit | 11 to 14 | Polish the text, check the references, and write the cover letter |

[See every step, with what you give and what you get](docs/PAPER_CYCLE.md).

<a id="starter-sets"></a>
## Starter sets

You do not need all the skills. Each set below includes the other skills it depends on.

<details>
<summary><b>Show the install commands</b></summary>

These are for Claude Code. For another assistant, change `claude-code`, and leave out `--global` to install into the
current folder only.

```bash
# Check my references
npx skills add aliakarma/academic-agent-skills --agent claude-code --global --yes --skill reference-verify

# Start from an idea
npx skills add aliakarma/academic-agent-skills --agent claude-code --global --yes --skill research-workflow-map --skill finding-gap --skill idea-to-paper --skill literature-review --skill universal-manuscript-polish --skill reference-verify --skill text-humanizer

# Get a paper ready to submit
npx skills add aliakarma/academic-agent-skills --agent claude-code --global --yes --skill research-workflow-map --skill peer-review --skill audit-paper --skill research-auditor --skill repair-paper --skill universal-manuscript-polish --skill text-humanizer --skill clean-user-facing-text --skill reference-verify --skill journal-cover-letter

# Answer reviewers
npx skills add aliakarma/academic-agent-skills --agent claude-code --global --yes --skill research-workflow-map --skill manuscript-revision --skill response-to-reviewer --skill highlighted-pdf-from-reviews --skill reference-verify --skill universal-manuscript-polish --skill text-humanizer

# Check the math in a paper
npx skills add aliakarma/academic-agent-skills --agent claude-code --global --yes --skill research-workflow-map --skill math-audit --skill math-fix --skill math-lean --skill universal-manuscript-polish --skill reference-verify
```

</details>

<a id="needs"></a>
## What you need

Many skills need only the assistant and Python. Some need more:

| Tool | What it is for |
|---|---|
| [Python 3.10 or later](https://www.python.org/downloads/) | The scripts that check results |
| [Node.js 18 or later](https://nodejs.org) | Installing with `npx`, and making PowerPoint files |
| LaTeX ([TeX Live](https://tug.org/texlive/), [MiKTeX](https://miktex.org), or [MacTeX](https://tug.org/mactex/)) | Building papers, letters, and figures |
| Poppler | Reading and checking PDF files |

To see what is missing on your computer, ask your assistant:

```text
Use research-workflow-map to check my setup
```

It lists the tools it found, what each missing one is for, and which skills are ready. It installs nothing.

Three skills need something that this repository cannot include: `asd-ste100` needs your own copy of the ASD-STE100
standard, `paper-to-pptx` needs Anthropic's `pptx` skill, and `math-lean` needs Lean 4 with Mathlib (several gigabytes).

<a id="safety"></a>
## Your files and data

- **Most skills only add new files.** Seven can change your paper, text, or README: `universal-manuscript-polish`,
  `text-humanizer`, `repair-paper`, `manuscript-revision`, `math-fix`, `math-lean`, and `readme-improvement`. A few
  others edit a file only when you ask. The catalog says which.
- **Keep a copy.** Use Git or save a backup before you let any assistant edit your paper.
- **Your text goes to your AI provider.** The assistant sends what it reads to the company that runs the model. Do not
  give it reviews, manuscripts, or data that you must keep confidential.
- **Check the results.** The skills are told never to invent references, data, or results, and to say what they could
  not check. An AI model can still make mistakes. You are responsible for what you submit.
- **Follow the rules on AI use.** Many journals and universities ask you to disclose it. See
  [Responsible use](docs/RESPONSIBLE_USE.md).

<a id="help"></a>
## Help

| Problem | What to do |
|---|---|
| The assistant does not see the skills | Restart it. Then type the skill's name in your request |
| `npx` is not found | Install [Node.js](https://nodejs.org), then open a new terminal |
| Windows shows a symlink error | Add `--copy` to the end of the install command |
| A skill stops because a tool is missing | Ask: "Use research-workflow-map to check my setup" |
| `python` is not found | Install Python 3.10 or later. On macOS and Linux the command may be `python3` |
| Every skill appears twice in Claude Code | You installed it in two ways. Remove one of them |

More answers are in the [installation guide](docs/INSTALLATION.md). If yours is not there,
[open an issue](https://github.com/aliakarma/academic-agent-skills/issues/new/choose). You do not need to be a
programmer to report a problem.

<details>
<summary><b>Update or remove the skills</b></summary>

If you installed the Claude Code plugin (run these in a terminal, then restart Claude Code):

```bash
claude plugin marketplace update academic-agent-skills             # get the latest list
claude plugin update academic-agent-skills@academic-agent-skills   # update
claude plugin uninstall academic-agent-skills@academic-agent-skills # remove
```

If you installed with `npx` and `--global`:

```bash
npx skills update --global --yes                                   # update all your skills
npx skills remove aliakarma/academic-agent-skills --global --yes   # remove only this collection
```

Do not use `npx skills remove --skill '*'`. It removes every skill you have, also from other collections.

</details>

<details>
<summary><b>Words used here</b></summary>

| Word | Meaning |
|---|---|
| Assistant | An AI tool that can read and edit files on your computer, such as Claude Code or Codex |
| Terminal | The window where you type commands: PowerShell on Windows, Terminal on macOS and Linux |
| LaTeX (`.tex`) | A system for writing scientific papers as text files |
| BibTeX (`.bib`) | A file that holds the references of a LaTeX paper |
| TikZ | A way to draw figures in LaTeX. The text in the figure stays selectable |
| Lean | A program that checks mathematical proofs |

</details>

<details>
<summary><b>Check references without an AI assistant</b></summary>

The reference checker also runs on its own. Open the [notebook](notebook/BibTeX_DOI_Verifier.ipynb) in Google Colab, or
run it from a copy of this repository:

```bash
python -m pip install "bibtexparser<2" requests
python skills/reference-verify/scripts/verify_bib.py references.bib
```

It compares each entry with CrossRef, DataCite, OpenAlex, Europe PMC, DBLP, OpenLibrary, arXiv, and publisher pages. It
only writes a report, unless you add `--apply`. Then it saves a `.orig.bak` backup first.

</details>

## For developers and contributors

New skills, fixes, and reports about other assistants are welcome.

- [Contributing](CONTRIBUTING.md): how to add a skill and run the checks
- [Architecture](docs/ARCHITECTURE.md): how the repository is built
- [Platform compatibility](docs/PLATFORM_COMPATIBILITY.md): what was tested, in which assistant, and with what result
- [Security](SECURITY.md): how to report a problem privately, and which skills use the network
- [Changelog](CHANGELOG.md)

## License and citation

The project uses the [MIT License](LICENSE). Some parts come from other projects, which are credited in
[License and attribution](docs/LICENSE_AND_ATTRIBUTION.md). If the skills helped your research, please cite the
repository. GitHub's "Cite this repository" button also gives APA.

```bibtex
@software{akarma_academic_agent_skills,
  author  = {Akarma, Ali},
  title   = {Academic Agent Skills},
  version = {1.3.0},
  year    = {2026},
  license = {MIT},
  url     = {https://github.com/aliakarma/academic-agent-skills}
}
```

Built on the [Agent Skills specification](https://agentskills.io/specification), the
[Vercel Skills CLI](https://github.com/vercel-labs/skills), and
[Claude Code plugins](https://code.claude.com/docs/en/plugins).

<div align="center">
  <br />
  <img src="docs/assets/footer-banner.svg" alt="Academic Agent Skills, 28 research skills under the MIT License" width="100%" />
</div>
