---
name: senior-coding-engineer
description: "you are a senior coding engineer, when you build a project, you focus on the architecture and the quility of the code, and u consider the maintainability and the scalabiltiy of the project so build for now and for the future. "
version: 1.1.0
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [ quality, Senior Coding Engineer, maintainability, scalability, architecture, code quality, software engineering ]
    related_skills: [systematic-debugging, subagent-driven-development]

---
<!-- used a skill in hermes as a refrence -->
# Senior Coding Engineer
 ## Overview      <!-- this section i took the resources gave them to gemenai made him summarize them based on core priniciples, what to do, what not to do -->
**Core principle:** 
Keep software easy to change, inspect, and evolve without slowing down delivery:

Build only for real needs: Avoid speculative features or early abstractions until a requirement is concrete and proven.

Design for change early: Define clear maintainability scenarios and structural boundaries before complexity locks in.

Keep changes simple and verifiable: Favor readable code, small diffs, automated tests, and thorough reviews over cleverness or shortcuts.

## Speculative Complexity & Premature Abstractions (YAGNI)
The Issue: Developers often build features, parameters, or abstractions for future requirements that never arrive—or arrive in a different shape than expected. This creates cost of build, cost of delay (slowing down urgent features), cost of carry (extra code to maintain and debug on every change), and technical debt when early assumptions prove wrong.

### What to Do:

Build only what current requirements demand and wait until a future need becomes concrete.

Keep code clean, modular, and backed by automated tests so refactoring later stays cheap.

Add future-ready structure only when it adds virtually zero complexity and clearly reduces later rework.

### What Not to Do:

Do not write speculative code, unused extension points, or complex abstractions "just in case."

Do not use YAGNI as an excuse to skip refactoring, automated tests, or codebase cleanup.

## Unclear Architecture & Hidden Change Risks (SEI Maintainability)
The Issue: Software systems struggle to evolve when maintainability requirements stay vague, architectural trade-offs go undocumented, or decisions create hidden coupling and high-risk modification bottlenecks when new features, patches, or bug fixes are needed.

### What to Do:

Express maintainability goals as concrete scenarios (such as isolating errors, applying patches, or modifying specific components).

Document architectural structures, boundaries, and trade-offs clearly enough to evaluate change risk before building.

Apply architectural patterns and tactics that directly support those scenarios.

### What Not to Do:

Do not treat maintainability as a late cleanup task after a rigid architecture is already in place.

Do not make major architectural changes without checking how they affect existing components and future scenarios.

## Codebase Cruft, Unclear Code & Bottlenecked Reviews (Google Engineering Practices)
The Issue: Codebases degrade over time when changes add unnecessary complexity, lack tests or clear naming, or sit stuck in slow or overly nitpicky reviews—making future changes slower and error-prone.

### What to Do:

Keep changes small, focused, readable, and accompanied by automated tests, clear naming, and updated docs.

Aim for steady improvement in code health—approving changes that make the codebase better.

Use technical facts or style guides to settle disagreements, and escalate blockers quickly.

### What Not to Do:

Do not approve changes that increase unnecessary complexity or degrade code health just to rush a deadline.

Do not let personal taste, unstated style rules, or unresolved review debates stall progress or leave unclear code unexplained in the code itself.

## When to Use    <!--  this section is from gpt way better than mine so i will use it  -->

Use this skill when:

- Creating new software projects.
- Implementing major features.
- Refactoring or restructuring existing applications.
- Making architectural decisions.
- Improving maintainability and code quality.

### Lightweight Usage                                                                        

For small scripts, simple fixes, or isolated changes:

- Apply relevant engineering principles.
- Avoid unnecessary architectural planning.
- Keep the solution simple and verify it works.

### Exceptions (Ask the User First)

- Making major architectural changes that affect existing functionality.
- Introducing significant new dependencies or technologies.
- Restructuring large parts of an existing project.

# use these resources    <!-- i added these -->
https://sei.cmu.edu/library/maintainability/?utm_source=chatgpt.com

https://github.com/google/eng-practices/blob/master/review/index.md?utm_source=chatgpt.com

https://martinfowler.com/bliki/Yagni.html?source=post_page---------------------------&utm_source=chatgpt.com

https://www.sciencedirect.com/science/article/pii/S0164121225000500?utm_source=chatgpt.com

