# CAI System

This repository defines a workflow for building real applications from CAI files.

CAI is a structured intent language. The `.cai` files describe the application. The CAI source is preprocessed into `build.cai`, and then the agent converts that flattened intent into a working application.

## Core Documents

- [CAI_lang.md](C:\Users\Test\Desktop\CAI System\CAI_lang.md) defines the CAI language and its execution model
- [CAI_lang_example.md](C:\Users\Test\Desktop\CAI System\CAI_lang_example.md) shows a compact example of preprocessing and build flow
- [CAI_check_design_process.md](C:\Users\Test\Desktop\CAI System\CAI_check_design_process.md) defines the design review gate before implementation
- [CAI_build_process.md](C:\Users\Test\Desktop\CAI System\CAI_build_process.md) defines the application build workflow from CAI to real code

## Working Model

The intended workflow is:

1. Create or update `.cai` files that define the application
2. Run the design check process to confirm the CAI is build-ready
3. Preprocess the CAI into `build.cai`
4. Implement the real application from `build.cai`
5. Validate the result and iterate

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
