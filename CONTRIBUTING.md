# Contributing to OpenAI-Sora-SV

Thanks for helping. This project is currently a skeleton with a minimal Python example and tests. Follow these small, focused guidelines so maintainers can review changes quickly.

Before you open a PR
- Run the tests locally: create a venv, install deps, and run `pytest`.
- Keep changes small and self-contained. If you add runtime dependencies, include them in `requirements.txt` and explain why.
- Do not add code that downloads and executes remote binaries or scripts without an audit comment and checksum.

Style and tests
- Prefer small unit tests (pytest) that run quickly on CI (under a minute).
- Document heavy or GPU-only features with a clear README section and provide a CPU-only fallback.

CI
- This repo has a basic GitHub Actions workflow `.github/workflows/ci.yml` that runs tests on push and PR to `main`.

If in doubt
- Open an issue describing the change and why it’s needed.
