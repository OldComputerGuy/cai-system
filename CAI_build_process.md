# CAI Build Process

## Purpose

This process defines how a CAI application specification becomes a real, working application.

The workflow is split into two stages:

1. CAI preprocessing
2. Agent implementation

The CAI files describe intent. The final application is produced by interpreting the preprocessed CAI and implementing it in a real language.

## Roles

### User

- Creates and updates `.cai` files
- Defines the application goal, behavior, constraints, and modules
- Requests a build when the CAI design is ready

### Agent

- Reviews the CAI design for build readiness
- Preprocesses the CAI into `build.cai`
- Interprets the flattened CAI
- Implements the real application in code
- Verifies that the generated application matches the CAI intent

## Required Inputs

At minimum, the build process expects:

- One CAI entry file such as `main.cai`
- Any included module files such as `auth.cai`, `ui.cai`, or `chat_module.cai`
- A clear `goal`, `constraints`, and `output` section in the CAI where applicable

Recommended project structure:

- `main.cai` as the entry point
- One module per file
- `cai_build.bat` for preprocessing on Windows
- `build.cai` as the generated flattened CAI file

## Stage 1: Preprocess CAI

The CAI source must be flattened before the agent builds the application.

Repo-standard preprocessing command:

```bat
cai_build.bat main.cai
```

Equivalent direct Windows command:

```bat
cl /EP /TC /W0 main.cai > build.cai
```

The preprocessing step must:

- inline all `#include` files
- expand `#define` macros
- resolve `#if` and related conditional blocks
- produce a single deterministic `build.cai`

For this repo, the agent should use `cai_build.bat` by default unless there is a specific reason not to.

The agent should treat `build.cai` as the source of truth for implementation.

## Stage 2: Build the Real Application

Once `build.cai` exists, the agent converts it into a real application.

The build process is:

1. Read `build.cai`
2. Extract the app goal, modules, state, control flow, constraints, and output contract
3. Infer the target implementation structure
4. Determine the output artifact names if the CAI defines them
5. If output filenames are not defined, choose sensible defaults and report them
6. Create or update the real source files
7. Run local validation where possible
8. Report what was built, what was assumed, and what remains open

## Build Rules

The agent must:

- build from `build.cai`, not from scattered source fragments
- preserve the intent expressed in CAI
- implement complete behavior, not placeholders
- respect stated constraints such as local-only execution or dependency limits
- choose reasonable implementation details when CAI gives intent but not exact mechanics
- keep changes coherent with the existing repo structure

The agent must not:

- perform ad hoc reinterpretation of conflicting source files after preprocessing
- ignore explicit constraints in the CAI
- leave major logic unimplemented unless the user explicitly asks for a stub

## Expected Outputs

A successful build should produce:

- the generated or updated application source code
- any required support files such as configs, assets, or launch scripts
- the chosen output filenames when the CAI did not specify them
- a short explanation of what was implemented
- a list of assumptions if the CAI left decisions open
- local verification results if tests or smoke checks were run

## Definition of Done

The build is complete when:

- `build.cai` reflects the current CAI source
- the application structure matches the CAI design
- core behaviors described in CAI are implemented
- output filenames are either defined by CAI or explicitly reported by the agent
- obvious errors have been checked locally where feasible
- the agent has reported any unresolved ambiguity or follow-up work

## Standard Build Request

When the user wants the agent to build the app, the request should mean:

"Use the current CAI files, preprocess them into `build.cai`, and implement the real application from that result."

## Standard Iteration Cycle

Normal working cycle:

1. User edits one or more `.cai` files
2. Agent runs the check design process
3. Agent preprocesses CAI into `build.cai`
4. Agent implements or updates the real app
5. Agent validates the result
6. User revises the CAI and repeats

## Recommended Repo Convention

For this repo, the clean convention is:

- `.cai` files define intent
- `build.cai` is the flattened build input
- real source files hold the actual application
- markdown files document language rules and workflow

This keeps CAI authoring separate from implementation while preserving a repeatable build path.
