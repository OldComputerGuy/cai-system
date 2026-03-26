# Tutorial: Hello World CAI

## Purpose

This tutorial explains the simplest CAI example in this repo: [main.cai](./main.cai).

It is a minimal app definition used to show:

- basic CAI structure
- preprocessing into `build.cai`
- building a real app from a very small design

## Source File

The source design is:

- `main.cai`

## CAI Source

```text
goal:
     hello world example
	 
constraints:
    must run locally
    no external dependencies	 

output:
    language: python
    format: single file
    must_run: true

#define DEBUG 1
#include "chat_module.cai"

main()
{
#if DEBUG
    print "debug mode"
#endif

    chat_module.respond("hello world")
}
```

Included module:

```text
module chat_module
{
    export function respond(text)
    {
        print text
    }
}
```

This example currently defines:

- a `goal`
- `constraints`
- an `output` contract
- a `main()` function
- a module include

## What It Does

The app is a hello world style example.

Behavior:

1. prints `debug mode`
2. calls `chat_module.respond("hello world")`

The included module prints the text it receives.

## Why This Example Matters

`main.cai` is the smallest useful tutorial because it shows the core CAI pattern:

1. define the app intent
2. include modules if needed
3. preprocess into `build.cai`
4. build a real application from the flattened CAI

## Files Involved

- `main.cai`
- `chat_module.cai`
- `cai_build.bat`
- `build.cai`
- `app.py`

## Step 1: Read The CAI

Important parts of `main.cai`:

- `goal:` describes the example
- `constraints:` says it must run locally with no external dependencies
- `output:` says the generated app should be single-file Python
- `#include "chat_module.cai"` pulls in the module
- `main()` defines the actual behavior

## Step 2: Preprocess It

Use:

```bat
cai_build.bat main.cai
```

This generates `build.cai`.

The generated `build.cai` is the flattened version of the design. It is what the agent should build from.

## Step 3: Check It

Ask the agent:

```text
check main.cai
```

This should make the agent:

1. preprocess `main.cai`
2. inspect `build.cai`
3. report whether the CAI is ready to build

## Step 4: Build It

Ask the agent:

```text
build main.cai
```

Or:

```text
rebuild main.cai
```

The agent should:

1. run `cai_build.bat main.cai`
2. read `build.cai`
3. generate the real Python app

## Output

The built example app is:

- `app.py`

Generated Python:

```python
"""Single-file Python app generated from build.cai."""


def chat_module_respond(text: str) -> None:
    print(text)


def main() -> None:
    print("debug mode")
    chat_module_respond("hello world")


if __name__ == "__main__":
    main()
```

Expected behavior:

- prints `debug mode`
- prints `hello world`

## What To Learn From This Example

Use this tutorial to understand:

- how CAI intent maps to a real app
- how modules are included
- how `build.cai` becomes the implementation input

This is the right starting point before moving to `test1.cai` or `test2.cai`.
