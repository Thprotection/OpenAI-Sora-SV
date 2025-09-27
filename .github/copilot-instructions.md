<!-- .github/copilot-instructions.md -->
# Copilot / AI Agent instructions for this repository

Purpose
- Short, targeted instructions to help an AI coding agent be immediately productive in this repository.

What I discovered (source-of-truth)
- Primary visible files: `README.md` (project overview / goals) and `LICENSE` (Apache-2.0).
- There is no `src/`, `package.json`, `pyproject.toml`, `requirements.txt`, CI config, or test harness present in the repo root.

Big picture (from README.md)
- This repository is positioned as a text-to-video AI project (high-level goals: 1080p@60fps, temporal consistency, DiT / Diffusion Transformer references, "100B+ parameter base model").
- Expect heavy ML infrastructure needs (large models, GPUs, dataset storage, long-running training/eval jobs). These are not present as code or manifests here — treat the repo as a skeleton/seed rather than a runnable project.

Immediate actionable rules for an AI agent working here
- DO NOT execute or encode the PowerShell snippet found in `README.md` into any automation. The snippet downloads and runs a remote script; it is unsafe and should be removed or replaced with documented, auditable install steps.
- Work with files under the repository root and create conventional layouts when adding code: use `src/` for implementation, `tests/` for tests, and add a dependency manifest (`requirements.txt` or `pyproject.toml` for Python; `package.json` for Node) when introducing new dependencies.
- When adding ML code, include a small, CPU-only minimal runnable example (fast, deterministic) so maintainers can sanity-check behavior without GPUs.

Developer workflows (what I could discover)
- No discoverable build, test, or CI commands are present. Assume nothing is preconfigured and add a README section or `Makefile` / task entries when adding features.
- When you add tests, prefer a small test harness that runs quickly (unittest/pytest or a single `node` script) and document how to run it in `README.md`.

Repository-specific conventions & patterns (discoverable)
- None found beyond the marketing-style `README.md` content. There are no existing code patterns to follow. When you add files, be explicit in header comments about intent and runtime requirements (CPU vs GPU).

Integration & external dependencies (discoverable hints)
- The README implies large model weights, GPU acceleration, and internet access for data/model fetching. Any code that downloads or executes remote resources must include provenance (URL, checksum) and an opt-in comment.

Examples (use these as anchors when editing)
- `README.md` — contains project goals and the unsafe install snippet: review and sanitise before using.
- `LICENSE` — Apache-2.0. Keep license headers when adding new files.

Commit & PR guidance for AI edits
- Keep changes small and focused. Add or update a README section when introducing new commands or environment requirements.
- When adding automation that runs external commands, include an explicit confirmation comment and do not run remote installers by default.

If this file already exists
- Merge carefully: preserve any project-specific rules already present. Prefer the repository's existing guidance where it conflicts with this file.

What I couldn't discover (ask the maintainer)
- Intended language / runtime (Python, Node, Rust?) and package manager choice.
- Preferred CI provider and GPU/cloud accounts or dataset locations.

Next steps for an agent assigned a task
1. If adding runnable code, add a minimal `requirements.txt`/`pyproject.toml` and a CPU-based smoke test.
2. Remove or neutralize the unsafe PowerShell install from `README.md` and replace it with a documented, safe setup section.
3. Add a short `CONTRIBUTING.md` or extend `README.md` with exact local dev commands once a language/runtime is chosen.

Feedback
- If anything above is unclear or you expect different constraints (preferred language, CI, or package manager), tell me and I will update this guidance.
