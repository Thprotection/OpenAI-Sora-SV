"""
Minimal, CPU-only example for OpenAI-Sora-SV.

This file intentionally keeps logic tiny and testable. When adding
real ML code, document runtime requirements (CPU vs GPU) at the top
and provide a small CPU fallback for maintainers.
"""

def greet() -> str:
    """Return a short greeting used by the smoke test."""
    return "Hello from OpenAI-Sora-SV minimal Python example"


if __name__ == "__main__":
    print(greet())
