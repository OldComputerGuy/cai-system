# CAI Check Design Process

## Purpose

This process defines how the agent reviews a CAI application design before building it.

The goal is to catch ambiguity, missing requirements, and implementation risk before code generation starts.

This is a review gate, not the application build itself.

## When To Run It

Run the check design process whenever:

- a new CAI app is created
- major features are added
- architecture or platform assumptions change
- constraints change
- the user asks whether the CAI is ready to build

## Inputs

The review should use:

- the CAI source files such as `main.cai` and included modules
- the generated `build.cai` if preprocessing has already been run
- any supporting markdown that defines CAI rules or project conventions

If `build.cai` does not exist or is stale, the agent should regenerate it before final review.

The final readiness decision should be based on the flattened `build.cai`, because that is the exact input used for implementation.

## Review Goals

The design review answers these questions:

1. Is the application intent clear?
2. Is the app behavior complete enough to implement?
3. Are the constraints realistic and internally consistent?
4. Does the CAI imply a sound application structure?
5. Are there missing decisions that will materially affect the build?

## Review Checklist

### 1. Goal Check

Confirm that the CAI clearly states:

- what the app does
- who or what it interacts with
- what a successful run should accomplish

If the goal is broad or vague, the agent should narrow it into concrete behaviors before building.

### 2. Input and Output Check

Confirm that the CAI identifies:

- expected inputs
- expected outputs
- user interaction model if any
- file, network, or device usage if relevant
- output artifact naming if relevant, such as the intended script or app filename

If inputs and outputs are underspecified, the build will force unnecessary assumptions.

### 3. Constraints Check

Confirm that constraints are actionable:

- local only
- no external dependencies
- single file
- desktop app
- web app
- Python output
- JavaScript output

Constraints must not conflict. For example, "single file" and "modular plugin architecture" may require clarification.

### 4. Structure Check

Confirm that the CAI is organized into a buildable form:

- entry point is clear
- modules have distinct responsibilities
- exported functions are meaningful
- state and control flow are understandable

This is where the agent checks whether the CAI can map cleanly to a real codebase.

### 5. Behavior Completeness Check

Confirm that the CAI covers:

- startup behavior
- main runtime behavior
- error handling
- exit conditions
- key edge cases

If a critical path is missing, the agent should flag it before implementation.

### 6. Buildability Check

Confirm that preprocessing and implementation are practical:

- includes are valid
- there are no circular include patterns
- macros are understandable after expansion
- conditionals do not hide required behavior unexpectedly
- `build.cai` will be deterministic

### 7. Risk Check

Identify risks that can affect the build:

- ambiguous UI behavior
- unclear persistence model
- missing data model
- unspecified API contract
- platform mismatch
- hidden dependency requirements

The agent should surface these explicitly instead of silently guessing when the decision is important.

## Review Output

The check design process should end with one of three outcomes:

### Ready

The CAI is clear enough to preprocess and build with only minor implementation choices left to the agent.

### Ready With Assumptions

The CAI is mostly clear, but the agent must state the assumptions it will use during implementation.

### Not Ready

The CAI has material ambiguity, contradiction, or missing behavior and should be revised before building.

## Agent Response Format

When reporting a design check, the agent should summarize:

1. build readiness status
2. key assumptions
3. missing or weak areas
4. implementation risks
5. next action

Example next actions:

- "Ready to build from current CAI"
- "Ready if I assume local file storage"
- "Not ready until output format is defined"

## Relationship To Build Process

The check design process happens before or at the start of a build.

The sequence is:

1. review CAI design
2. resolve major ambiguity
3. preprocess into `build.cai`
4. build the real application

This reduces rework and makes the implementation step more deterministic.
