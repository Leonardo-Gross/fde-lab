# fde-lab

**My learning lab on the way to AI Engineer / Forward Deployed Engineer.**
Python, LLM APIs, RAG, evals and shipping to production, built in public, one milestone at a time.

![Python](https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white)
![uv](https://img.shields.io/badge/managed%20with-uv-DE5FE9)
![pytest](https://img.shields.io/badge/tested%20with-pytest-0A9EDC?logo=pytest&logoColor=white)
![Status](https://img.shields.io/badge/status-in%20progress-orange)

---

## Why this repo exists

I'm a developer moving into **AI engineering**: taking a real business problem, building an LLM-powered
solution for it, and proving that it works in production. This repo is where that happens in the open.

Everything here is written to answer three questions a team would ask before trusting an AI feature:

1. **Does it work?** Tests and evals, not just a nice demo.
2. **What does it cost?** Tokens, latency and dollars per request, measured.
3. **Can we change it safely?** CI, feature flags and a rollback plan.

## Anchor project: LGPD assistant

A question-answering assistant over Brazil's data protection law
([LGPD, Lei 13.709/2018](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)).
It answers in plain language, **cites the exact article** it relied on, and says "I don't know"
when the law doesn't cover the question.

```mermaid
flowchart LR
    A[LGPD source text] --> B[Article splitter]
    B --> C[Embeddings]
    C --> D[(Postgres + pgvector)]
    Q[User question] --> E[Hybrid search]
    D --> E
    E --> F[LLM answer with citations]
    F --> G[Evals in CI]
```

**Planned stack:** Python · Claude API · Postgres + pgvector · FastAPI · Docker · GitHub Actions · Azure Container Apps

## Roadmap

Progress is updated as each milestone ships. Nothing is checked before it's done.

| When | Milestone | Status |
|---|---|---|
| Dec 2026 | Python foundations, written by hand, with tests | 🚧 In progress |
| Jan 2027 | CLI that splits the LGPD into structured articles (JSON) | ⏳ Planned |
| Jan 2027 | LLM API basics: model choice, tokens and cost | ⏳ Planned |
| Feb 2027 | Structured output (Pydantic) and tool use | ⏳ Planned |
| Feb 2027 | RAG v1: embeddings, pgvector, cited answers | ⏳ Planned |
| Mar 2027 | FastAPI + Docker, one-command setup | ⏳ Planned |
| Mar 2027 | Chunking and hybrid search, compared with numbers | ⏳ Planned |
| Mar 2027 | Cloud deploy with cost estimate | ⏳ Planned |
| Apr 2027 | Parametrized tests, evals and CI quality gate | ⏳ Planned |
| Apr 2027 | Feature flag, 10% → 100% rollout and rollback runbook | ⏳ Planned |
| May 2027 | MCP server exposing the LGPD search | ⏳ Planned |

## How I work here

- **Fundamentals by hand.** Some sessions are done with AI assistance turned off, to make sure I can
  write and debug the code myself.
- **AI coding agents with a plan.** When I use Claude Code or Cursor, the plan is written before any code,
  and every diff is reviewed line by line before it's merged.
- **Measure, then decide.** Design choices (chunking, model, prompt) come with the numbers that justify them.
- **Learning log.** [`diario.md`](diario.md) records what I studied and what I solved on my own;
  [`erros.md`](erros.md) records where I got stuck, so I can come back to it.

## Getting started

Requires [uv](https://docs.astral.sh/uv/). It installs the right Python version for you.

```bash
git clone https://github.com/Leonardo-Gross/fde-lab.git
cd fde-lab
uv sync
uv run pytest
```

Secrets (like the Claude API key, needed from January) go in a local `.env` file, which is never committed.
[`.env.example`](.env.example) lists the variable names.

## Repository layout

```
fde-lab/
├── src/fde_lab/     # source code
├── tests/           # pytest tests
├── notes/           # course and reading notes
├── diario.md        # learning log
├── erros.md         # where I got stuck, and why
├── .env.example     # environment variable names, no values
└── pyproject.toml   # dependencies and commands
```

## Contact

Feedback on the code or the approach is very welcome: open an issue, or reach me on
[GitHub](https://github.com/Leonardo-Gross).
