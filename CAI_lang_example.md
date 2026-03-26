# CAI Language Specification (v2.1)
## Coding Agent Interface (CAI)

CAI (Coding Agent Interface) is a structured pseudocode language designed to instruct AI coding agents to build, modify, and execute software systems.

CAI combines:
- Structured programming constructs
- Natural language instructions
- Deterministic preprocessing using a C-style preprocessor

---

# 🧠 What Makes CAI Different

CAI is not executed directly.

Instead, it works like a **compiled prompt system**:

1. You write CAI across multiple files
2. A preprocessor flattens everything into one file
3. The AI agent receives the final result and generates code

---

# ⚙️ Real Workflow (Important)

## Your Project Files

You may have:

- `main.cai`
- `chat_module.cai`
- `cai_build.bat`

---

## Step 1: Preprocess CAI

Using Microsoft C compiler:

```
cl /EP /TC /W0 main.cai > build.cai
```

Or using `cpp`:

```
cpp -P -traditional-cpp main.cai > build.cai
```

---

## What This Does

The preprocessor:

- Resolves `#include` → inserts file contents
- Expands `#define`
- Evaluates `#if` blocks

### Example

### Input (`main.cai`)
```
#define DEBUG 1
#include "chat_module.cai"

main()
{
#if DEBUG
    print "debug mode"
#endif
}
```

### Input (`chat_module.cai`)
```
module chat_module
{
    export function respond(text)
    {
        print text
    }
}
```

---

### Output (`build.cai`)

```
module chat_module
{
    export function respond(text)
    {
        print text
    }
}

main()
{
    print "debug mode"
}
```

---

## Step 2: Send to AI Agent

The AI agent receives ONLY:

- `build.cai`

The agent does NOT:
- load files
- resolve includes
- evaluate macros

---

# 📦 Preprocessing Rules

## Required

All CAI must be preprocessed before use.

## Supported Tools

- `cpp` (recommended)
- `cl.exe` (Windows native)

---

# ⚠️ Important Notes for CL.exe

When using `cl.exe`:

```
cl /EP /TC /W0 main.cai > build.cai
```

Flags:
- `/EP` → output preprocessed code
- `/TC` → treat file as C
- `/W0` → suppress warnings

---

# 🧩 Modules

Modules provide structure.

```
module chat_module
{
    export function respond(text)
    {
        print text
    }
}
```

Rules:
- One module per file (recommended)
- Use `export` for public functions

---

# 🧱 Language Structure

## System

```
@system "python"
```

---

## Intent

```
goal:
    echo user input

constraints:
    must run locally

output:
    language: python
    must_run: true
```

---

## State

```
state:
    exit_flag = false
```

---

## Control Flow

```
loop while (exit_flag == false)
{
    ...
}

if condition
{
    ...
}
```

---

## Instructions

```
get user input
print output
initialize system
```

---

# 🤖 Agent Rules

The agent MUST:

- Use the preprocessed CAI only
- Generate complete working code
- Follow goal and constraints

The agent MUST NOT:

- Attempt preprocessing
- Resolve includes
- Interpret macros

---

# 📌 Summary

CAI is a **preprocessed intent language**.

Pipeline:

CAI (multi-file)
→ Preprocessor (cl.exe or cpp)
→ build.cai (flattened)
→ AI agent
→ Working code

---

# 🧠 Key Insight

CAI moves complexity OUT of the AI and INTO preprocessing.

This makes results:
- More reliable
- More predictable
- Easier to debug
