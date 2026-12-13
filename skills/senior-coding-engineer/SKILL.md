---
name: senior-coding-engineer
description: "Use when building, refactoring, or reviewing software where maintainability and evolvability matter: applies YAGNI, explicit architectural boundaries, small reviewable changes, and continuous code health. Triggers on new projects, major features, refactors, architecture decisions, and code-quality or review work. Skip for one-off scripts and isolated trivial fixes."
version: 1.2.0
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [quality, Senior Coding Engineer, maintainability, scalability, architecture, code quality, software engineering, YAGNI, code review]
    related_skills: [systematic-debugging, subagent-driven-development, test-driven-development, requesting-code-review]

---

# Senior Coding Engineer

## Use this when

- Creating a new software project or implementing a major feature.
- Refactoring or restructuring an existing application.
- Making an architectural decision: boundaries, dependencies, data flow, ownership.
- Improving maintainability or code quality, or reviewing a change for maintainability.

For a one-off script, an isolated bug fix, or a one-line change, use the lightweight path below instead.

## Core principle

Keep software easy to change, inspect, and evolve without slowing delivery:

- **Build only for real needs.** Avoid speculative features or early abstractions until a requirement is concrete and proven.
- **Design for change early.** Define maintainability scenarios and structural boundaries before complexity locks in.
- **Keep changes simple and verifiable.** Favor readable code, small diffs, automated tests, and thorough review over cleverness or shortcuts.

## Workflow (scale the depth to the change)

1. **Frame the need.** What problem, for whom, and what is the smallest version that solves it? Name the constraint that makes it non-trivial. If the requirement is still hypothetical, stop and ask.
2. **Map the change.** Which components or boundaries it touches, what it must not touch, and which existing contracts or conventions it depends on. If the boundary decision is not obvious, write it down before coding.
3. **Choose the simplest structure that supports the change you can foresee.** One clean seam beats three speculative ones. Add future-ready structure only when it adds virtually no complexity and clearly reduces rework.
4. **Build in small, coherent steps.** Each step should run and be reviewable. Do not mix a feature with unrelated drive-by refactors.
5. **Verify.** Automated tests for the behavior that matters, including the failure path, plus a manual check of the real flow. If a test is hard to write, treat that as design feedback. Claim done only when you ran it and saw it work.
6. **Review the diff yourself.** Look for unnecessary complexity, dead code, misleading names, missing error handling, and undocumented decisions.

## Speculative complexity and premature abstraction (YAGNI)

**The issue:** code, parameters, or extension points built for requirements that never arrive — or arrive in a different shape than expected. That is build cost, delay cost, carry cost, and debt when the early assumption is wrong.

**What to do:**
- Build only what current requirements demand; wait until a future need becomes concrete.
- Keep code clean, modular, and test-backed so refactoring later stays cheap.
- Add structure only when it is nearly free and clearly reduces later rework.

**What not to do:**
- Do not write speculative code, unused extension points, or abstractions "just in case."
- Do not use YAGNI as an excuse to skip refactoring, tests, or cleanup.

## Unclear architecture and hidden change risk

**The issue:** systems resist change when maintainability goals stay vague, trade-offs go undocumented, or decisions create hidden coupling and modification bottlenecks.

**What to do:**
- Express maintainability goals as concrete scenarios: isolating an error, applying a patch, modifying one component.
- Document structure, boundaries, and trade-offs well enough to judge change risk before building.
- Apply patterns and tactics that directly support those scenarios, not patterns that merely sound architectural.

**What not to do:**
- Do not treat maintainability as a late cleanup task after a rigid architecture is fixed.
- Do not make major architectural changes without checking the effect on existing components and future scenarios.

## Codebase cruft and bottlenecked reviews

**The issue:** codebases degrade when changes add complexity, lack tests or clear names, or sit in slow, nitpicky reviews — making every future change slower and riskier.

**What to do:**
- Keep changes small, focused, readable, tested, clearly named, and documented where behavior or setup changes.
- Aim for steady improvement in code health: prefer changes that leave the codebase better than they found it.
- Settle disagreements with technical evidence or explicit style guides, and escalate blockers quickly.

**What not to do:**
- Do not approve changes that add unnecessary complexity or degrade code health just to hit a deadline.
- Do not let personal taste, unstated style rules, or unresolved debates stall progress or leave unclear code unexplained.

## Checklists

**Before writing code**
- [ ] Is the requirement concrete, or am I building for a hypothetical?
- [ ] What is the simplest design that solves it today?
- [ ] Which existing component already owns this responsibility? Am I duplicating it?
- [ ] What will make this hard to change later, and can I reduce it now at near-zero cost?
- [ ] Which test proves the behavior, including the failure case?

**While writing**
- [ ] Names describe behavior, not types or mechanisms.
- [ ] One reason to change per module; dependencies point in one direction.
- [ ] Errors are handled where they can be acted on, with useful context.
- [ ] No unused parameters, flags, config, or extension points "for later."
- [ ] Comments explain why, not what.

**Before calling it done**
- [ ] Tests pass, and the new behavior has a test.
- [ ] Ran the actual flow, not just the happy path.
- [ ] Diff is small and focused; no unrelated edits.
- [ ] Docs/README updated if behavior, setup, or public interface changed.
- [ ] Net complexity did not increase for the same capability.

## Lightweight usage

For small scripts, simple fixes, or isolated changes: apply the relevant principles, skip architectural planning, keep the solution simple, and verify it works.

## Exceptions — ask the user first

- Major architectural changes that affect existing functionality.
- Significant new dependencies or technologies.
- Restructuring large parts of an existing project.
- A requirement ambiguous enough that two plausible designs are both expensive to reverse.

## References

- SEI, Maintainability: https://sei.cmu.edu/library/maintainability/
- Google Engineering Practices, Code Review: https://github.com/google/eng-practices/blob/master/review/index.md
- Martin Fowler, YAGNI: https://martinfowler.com/bliki/Yagni.html
- Maintainability Index study (ScienceDirect): https://www.sciencedirect.com/science/article/pii/S0164121225000500