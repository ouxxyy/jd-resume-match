# jd-resume-match — Evidence-Based Resume-to-JD Matcher & Local Stdio MCP Server

<p align="center">
  <a href="README.md">🇨🇳 中文文档</a> ·
  <a href="https://albertou.redboook.cn/tools/resume-jd-check.html">🌐 Free Online Checker</a> ·
  <a href="https://ouxxyy.github.io/ouba-classmate/resume-check/">📝 10 Role Checklists</a> ·
  <a href="https://ouxxyy.github.io/ouba-classmate/en/benchmark/">📊 12-Repo Benchmark</a> ·
  <a href="https://github.com/ouxxyy/ouba-classmate">⭐ Main Suite (ouba-classmate)</a>
</p>

**`jd-resume-match`** is a **zero-hallucination, deterministic resume-to-JD matcher** designed for Claude Code, Cursor, Codex, and any MCP-compatible AI agent. Instead of letting an LLM hallucinate inflated achievements, it cites exact resume lines (`L1..Ln`), runs deterministic scoring (`jd-match-rubric/0.1.0`), flags evidence gaps, and generates an offline HTML audit report.

## ⚡ Quick Start (Zero Cloud Upload)

```bash
# 1. Install as an Agent Skill (Claude Code / Cursor / Codex)
npx skills add ouxxyy/ouba-classmate --skill jd-resume-match

# 2. Run Local Stdio MCP Server directly via uvx (zero third-party dependencies)
uvx --from "git+https://github.com/ouxxyy/jd-resume-match#subdirectory=mcp" jd-resume-match-mcp --self-test
```

### Claude Desktop / Cursor MCP Config

```json
{
  "mcpServers": {
    "jd-resume-match": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/ouxxyy/jd-resume-match#subdirectory=mcp",
        "jd-resume-match-mcp"
      ]
    }
  }
}
```

## ✨ Why Developers & Job Seekers Use It
- **Exact Line Citations (`L1..Ln`)**: Every matched JD requirement quotes your real resume text.
- **Deterministic Reproducible Score**: Same input always produces the exact same score—no LLM score drift.
- **100% Local Privacy**: Runs purely in local Python with zero external API calls.
- **Honest Boundary**: Focuses strictly on content evidence & JD alignment; does not render visual PDF resume layouts.

## 🔗 Related Open-Source Career Tools
- **Voice AI Mock Interviewer (Free Online Demo)**: [interview.redboook.cn](https://interview.redboook.cn/en/) · [GitHub](https://github.com/ouxxyy/ai-interviewer)
- **Live Career Intelligence Radar**: [ouxxyy.github.io/ouba-classmate/radar/](https://ouxxyy.github.io/ouba-classmate/radar/)
- **Full Agent Skills Suite**: [ouxxyy/ouba-classmate](https://github.com/ouxxyy/ouba-classmate)
