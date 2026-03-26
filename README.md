# CAI System

This repository defines a workflow for building real applications from CAI files.

CAI is a structured intent language. The `.cai` files describe the application. The CAI source is preprocessed into `build.cai`, and then the agent converts that flattened intent into a working application.

CAI works best as a design layer between raw prompting and direct coding. You keep more control over behavior, constraints, libraries, hardware requirements, and output format, while still letting the agent handle the heavy lifting of implementation. In practice, that means you get many of the benefits of AI speed without giving up as much control over the final application.

The main benefit of CAI is control. Instead of vague vibe coding where the AI fills in too much of the product direction on its own, CAI lets you define the application more explicitly while still getting the speed and productivity benefits of AI-assisted development. The result is AI productivity with much tighter control over what gets built.

The system is strongest when the CAI is concrete. Clear goals, explicit constraints, explicit output contracts, and explicit runtime flow make the build process much more reliable. If the CAI becomes vague, then important decisions drift back to the agent, which weakens the whole point of the system. Used with discipline, CAI can be a very practical way to create apps with AI while staying in charge of what is being built.

## Core Documents

- [CAI_lang.md](C:\Users\Test\Desktop\CAI System\CAI_lang.md) defines the CAI language and its execution model
- [CAI_lang_example.md](C:\Users\Test\Desktop\CAI System\CAI_lang_example.md) shows a compact example of preprocessing and build flow
- [CAI_check_design_process.md](C:\Users\Test\Desktop\CAI System\CAI_check_design_process.md) defines the design review gate before implementation
- [CAI_build_process.md](C:\Users\Test\Desktop\CAI System\CAI_build_process.md) defines the application build workflow from CAI to real code
- [CAI_usage_guide.md](C:\Users\Test\Desktop\CAI System\CAI_usage_guide.md) explains how to generate, check, build, and rebuild CAI apps

## Tutorials

- [tutorial_main_hello_world.md](C:\Users\Test\Desktop\CAI System\tutorial_main_hello_world.md) walks through the `main.cai` hello world example
- [tutorial_test1_chatterbox.md](C:\Users\Test\Desktop\CAI System\tutorial_test1_chatterbox.md) walks through the `test1.cai` Chatterbox CUDA text-to-speech app
- [tutorial_test2_whisper.md](C:\Users\Test\Desktop\CAI System\tutorial_test2_whisper.md) walks through the `test2.cai` Whisper CUDA microphone transcription app

## Working Model

The intended workflow is:

1. Create or update `.cai` files that define the application
2. Run the design check process to confirm the CAI is build-ready
3. Preprocess the CAI into `build.cai` using `cai_build.bat`
4. Implement the real application from `build.cai`
5. Validate the result and iterate

## Standard Commands

Common prompt patterns for this repo:

- `generate <file>.cai "<description of the app you want, including constraints>"`
- `check <file>.cai`
- `build <file>.cai`
- `rebuild <file>.cai`

## Preprocessing

Current Windows helper:

```bat
cai_build.bat main.cai
```

Equivalent direct command:

```bat
cl /EP /TC /W0 main.cai > build.cai
```

## Repo Convention

- `.cai` files are the source design
- `build.cai` is the flattened agent input
- source code files are the real implementation
- markdown files define the language and workflow

## Expected Collaboration

You define the app in CAI.

The agent:

- checks the design
- preprocesses the CAI
- builds the real application
- validates the result
- reports assumptions and open issues when needed

If the CAI does not specify an output filename, the agent will choose a sensible default and report it as part of the build result.
