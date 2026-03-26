# CAI Usage Guide

## Purpose

This guide explains:

- how to write CAI files
- how to ask the agent to generate a CAI design
- how to ask the agent to check a CAI design
- how to ask the agent to build a real app from CAI

## Core Idea

CAI is the design layer.

You write `.cai` files that describe what the app should do.

The workflow is:

1. write or update one or more `.cai` files
2. optionally ask the agent to generate a starting CAI file from an app description
3. preprocess the CAI into `build.cai`
4. have the agent review the design
5. have the agent build the real application from `build.cai`

## Supported Commands

These are the standard prompt patterns for this repo:

- `generate <file>.cai "<description of the app you want, including constraints>"`
- `check <file>.cai`
- `build <file>.cai`
- `rebuild <file>.cai`

Meaning:

- `generate <file>.cai "..."` means create a new CAI design file based on the description
- `check <file>.cai` means preprocess it and review whether it is ready to build
- `build <file>.cai` means preprocess it and build the real app from the resulting `build.cai`
- `rebuild <file>.cai` means the CAI changed and the agent should regenerate `build.cai` and rebuild the app from the updated design

## Minimum CAI Structure

A practical CAI app definition should usually contain:

```text
@system "python"

goal:
    describe what the app does

constraints:
    must run locally
    describe required technologies or limits

output:
    language: python
    format: single file
    must_run: true

main()
{
    describe the runtime behavior
}
```

Useful optional sections:

- `strict: true`
- `state:`
- `tests:`
- module files included with `#include`

## Good CAI Writing Rules

When writing CAI:

- describe the app goal clearly
- describe the required runtime behavior in order
- state hard constraints explicitly
- specify the output contract clearly
- include failure handling for important cases
- include input and output behavior
- keep module responsibilities clear if you split across files

Avoid:

- vague goals like "make something cool"
- hidden assumptions about libraries or hardware
- skipping save behavior, error behavior, or exit behavior
- relying on the agent to guess the target platform

## Preprocessing

In this repo, preprocess CAI with:

```bat
cai_build.bat main.cai
```

Or for another entry file:

```bat
cai_build.bat test2.cai
```

This generates `build.cai`, which is the flattened input used for implementation.

## How To Ask For CAI Generation

Use prompts like:

- `generate test3.cai "a local desktop app that captures screenshots and saves them as png files, no network access, single file python"`
- `generate notes_app.cai "a local note taking app with autosave, sqlite storage, and a simple web UI"`

What the agent should do:

1. create the requested `.cai` file
2. turn the natural-language app description into `goal`, `constraints`, `output`, and `main()` behavior
3. include important failure handling and runtime behavior
4. keep the design aligned with the stated constraints

## How To Ask For A Design Check

Use prompts like:

- `check main.cai`
- `check test2.cai`
- `run the design check on test2.cai`
- `is this CAI ready to build?`

What the agent should do:

1. preprocess the CAI into `build.cai`
2. review the flattened design
3. report whether it is `Ready`, `Ready With Assumptions`, or `Not Ready`
4. list missing pieces, assumptions, and risks

## How To Ask For A Build

Use prompts like:

- `build main.cai`
- `build test2.cai`
- `use cai_build.bat and build test2.cai`
- `rebuild test1.cai from the updated CAI`
- `rebuild test2.cai`

What the agent should do:

1. run `cai_build.bat` on the requested CAI file
2. read the resulting `build.cai`
3. implement the real application from the flattened CAI
4. validate the result where possible
5. report the built files and any assumptions

## Recommended Prompt Style

The clearest pattern is:

`generate <file>.cai "<description>"`

or:

`check <file>.cai`

or:

`build <file>.cai`

If you want to be explicit, use:

`Use cai_build.bat to preprocess <file>.cai, then build the app from build.cai`

## Example Build Request

```text
Build test2.cai. Use cai_build.bat first, then build build.cai into a single-file Python app.
```

## Example Generate Request

```text
Generate test3.cai "a local app that records the microphone, transcribes on CUDA, and saves a txt file, single file python, no network access"
```

## Example Check Request

```text
Check test2.cai. Use the flattened build.cai as the final review input and tell me if it is ready to build.
```

## Expected Agent Behavior

When you ask for a check:

- the agent should review the CAI before implementation
- the agent should call out ambiguity instead of silently guessing on important design decisions

When you ask for a build:

- the agent should use `build.cai` as the source of truth
- the agent should implement the requested app, not just describe how to do it
- the agent should keep the result aligned with the CAI constraints

When you ask for generation:

- the agent should create the `.cai` file itself
- the agent should translate the app description into a buildable CAI design
- the agent should preserve explicitly stated constraints instead of weakening them

## Practical Workflow

Normal loop:

1. write or edit a `.cai` file
2. ask the agent to check it
3. fix any design problems
4. ask the agent to build it
5. test the real app
6. revise the CAI and repeat

## Notes

- `build.cai` is a generated build artifact, not the source design
- the `.cai` files are the source design
- if hardware or runtime requirements matter, state them in `constraints:`
- if a library must be used, name it explicitly in `constraints:`
