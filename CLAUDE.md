Coding Agent Guidelines

This project uses a strict set of rules to keep generated code concise, consistent, and maintainable.
Any coding agent contributing to this repository must follow the rules below.

1. Be Concise
d

Prefer minimal, clear solutions over verbose ones.

No unnecessary abstractions.

dont write comments in the code, unless for very comlex functions
No excessive comments—only clarify non-obvious logic.

Keep function names short but expressive.

Return early; avoid deep nesting.

2. Use OOP (When Coding From Scratch)

When writing new modules or implementing new features:

Required:

Prefer FACADE pattterns (no side effects).

Use immutability by default.

Favor function composition over classes or inheritance.

Avoid shared state and global variables.

Minimize mutation—if unavoidable, isolate it.

Use higher-order functions where relevant.

Not allowed:


Tight coupling between functions.

3. Refactoring Must Use the Classic Facade Pattern

When improving, restructuring, or simplifying existing code:

Required:

Implement a Facade Interface that exposes a minimal, clean API.

Hide underlying complexity behind the facade.

Keep internal modules decoupled and self-contained.

Preserve backward compatibility through the facade.

Facade Rules:

The facade should be the only public entry point for the module.

The facade coordinates calls to underlying components.

Submodules should not depend on each other—only on the facade if needed.

use dependency injection dont create a miss
try as possible as you can to handle every part in its module and then enject it and the call must be simple as possible as you can.

User passes simple inputs (prompt, file paths), module handles everything (loading, parsing, API calls, formatting).