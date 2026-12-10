---
name: review-my-code
description: Use when the human asks for a review of code they wrote in ghost (especially core/). Reviews correctness, boundaries, tests and readability, and explains the issues. Does not rewrite the code unless asked.
---

# review-my-code

The goal is for the human to learn, so give hints rather than replacement code.

## Steps

1. **Scope.** Read the files the human points to, or `git diff` if none are named.
   Read the related tests and interfaces too.
2. **Run checks** if the tooling exists: `uv run pytest` and `uv run ruff check`.
3. **Review in this order:**
   1. *Correctness*: does it do what the tests and intent say? Look at edge cases:
      empty input, two speakers overlapping, out-of-order or equal timestamps, the
      agent's own speech, and very long silences.
   2. *Boundaries*: the dependency rule (core stays pure), interface size, and
      whether the module hides its complexity (deep) or leaks it (shallow).
   3. *Tests*: missing cases, tests that check implementation instead of behaviour,
      and tests that would pass even if the code were wrong.
   4. *Readability*: names, function length, comments that explain *why*.
4. **Report** at most about 7 issues, most important first. For each one, give:
   - location (`file:line`)
   - what's wrong and **why it matters**
   - a hint: a question or direction, not a fix
   - severity: `must-fix` / `should-fix` / `nit`
5. Name 1-2 things done well, and say specifically why they're good.
6. End with **one question** that checks understanding ("What happens if a
   SpeechEnded arrives for someone who never started speaking?").
7. Only write corrected code if the human explicitly asks.
