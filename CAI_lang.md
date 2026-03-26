# CAI Language Specification
## Coding Agent Interface (CAI)

CAI (Coding Agent Interface) is a structured pseudocode language designed to instruct AI coding agents to build, modify, and execute software systems.

CAI combines:
- Structured programming constructs (functions, loops, conditionals)
- Natural language instructions
- Deterministic preprocessing (via a C-style preprocessor)

CAI is not executed directly. Instead, it is:
1. Preprocessed into a fully expanded form
2. Interpreted by an AI agent
3. Translated into real, working code

---

# 🧠 Core Principles

## 1. Intent Over Syntax
CAI describes *what should happen*, not how to implement it.

## 2. Structured + Natural Hybrid
CAI blends:
- Predictable structure (for parsing)
- Natural language (for flexibility)

## 3. Deterministic Input to Agent
All preprocessing (includes, macros, conditionals) is resolved **before** the agent sees the code.

## 4. Agent Responsibility
The agent must:
- Interpret intent
- Generate complete, runnable code
- Fill in implementation details
- Use best practices

---

# ⚙️ Execution Model

CAI operates in two stages:

## Stage 1: Preprocessing (Required)

All CAI files must be processed using a C preprocessor (`cpp`).

The preprocessor handles:
- `#include` (file inclusion)
- `#define` (macros)
- `#if`, `#ifdef`, `#endif` (conditional logic)

Output:
- A single, flattened CAI file

## Stage 2: Agent Execution

The AI agent receives ONLY the preprocessed CAI.

The agent MUST NOT:
- Resolve includes
- Interpret macros
- Perform dependency resolution

---

# 🧾 Preprocessing Rules

## Command

```
cpp -P -traditional-cpp main.cai > build.cai
```

## Flags

- `-P` removes line markers
- `-traditional-cpp` improves compatibility

## Responsibilities

The preprocessor must:
- Inline all includes
- Expand macros
- Resolve conditionals
- Produce deterministic output

---

# 📦 File Inclusion

## Syntax

```
#include "file.cai"
```

## Behavior

- Files are inlined recursively
- Order is preserved
- Circular includes must be avoided

---

# 🧩 Modules

Modules provide structure and namespacing.

## Definition

```
module module_name
{
    export function my_function()
    {
        ...
    }
}
```

## Rules

- One module per file (recommended)
- Module names must be unique
- Only `export` items are public
- Non-exported items are private

## Usage

```
module_name.function_name()
```

---

# 🧱 Language Structure

## System Directive

```
@system "python"
```

---

## Intent Blocks

### Goal

```
goal:
    describe the objective
```

### Constraints

```
constraints:
    must run locally
    no external dependencies
```

### Output Contract

```
output:
    language: python
    format: single file
    must_run: true
```

---

## State

```
state:
    exit_flag = false
```

---

## Functions

```
main()
{
    ...
}
```

---

## Control Flow

### Loop

```
loop while (condition)
{
    ...
}
```

### Conditional

```
if condition
{
    ...
}
```

---

## Instructions

Natural language statements describe actions:

```
initialize system
get user input
print output
```

---

# 🔑 Standard Action Keywords (Recommended)

- create
- initialize
- get
- set
- use
- print
- exit

---

# ⚠️ Error Handling

```
on failure:
    retry 3 times
    then exit
```

---

# 🧪 Testing Block (Optional)

```
tests:
    input: "hello"
    expected_output: "hello"

    input: "exit"
    expected_behavior: program terminates
```

---

# 🔒 Strict Mode

```
strict: true
```

---

# 🤖 Agent Behavior Rules

The agent MUST:

- Fully implement all behavior
- Produce complete, runnable code
- Follow constraints and output contract
- Use best practices
- Handle errors gracefully

The agent MUST NOT:

- Leave placeholders
- Ignore instructions
- Perform preprocessing tasks
- Overcomplicate solutions

---

# 📌 Summary

CAI is a **preprocessed intent language for AI agents**.

Pipeline:

CAI (multi-file)
→ C Preprocessor (cpp)
→ Flattened CAI
→ AI Agent
→ Working Code
