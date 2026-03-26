# Tutorial: Test1 Chatterbox TTS

## Purpose

This tutorial explains [test1.cai](./test1.cai), a CAI app that builds a local text-to-speech tool.

It shows how to define:

- a concrete runtime goal
- CUDA and library requirements
- a generated output file
- a real single-file Python build

## Source File

The source design is:

- `test1.cai`

## CAI Source

```text
@system "python"

goal:
    build a local command line app where the user types a phrase and chatterbox generates a spoken audio file that is saved to disk

constraints:
    must run locally
    must use chatterbox standard on CUDA for text to speech
    no network access
    output audio must be saved as a wav file
    generated application must be a single python file

output:
    language: python
    format: single file
    must_run: true

strict: true

state:
    phrase = ""
    output_path = ""
    synthesis_complete = false

main()
{
    print "Chatterbox text to speech"

    get user input for phrase

    if phrase is empty
    {
        print "Phrase cannot be empty"
        exit
    }

    set output_path = generate a safe wav filename in the current directory based on the current date and time

    initialize chatterbox text to speech engine

    if chatterbox is unavailable
    {
        print "Chatterbox is not installed or failed to load"
        exit
    }

    generate speech audio from phrase using chatterbox

    if audio generation fails
    {
        print "Failed to generate audio"
        exit
    }

    save generated audio to output_path as wav

    if save fails
    {
        print "Failed to save audio file"
        exit
    }

    set synthesis_complete = true

    if synthesis_complete
    {
        print "Saved audio file:"
        print output_path
    }
}
```

## What It Builds

This app:

1. asks the user for a phrase
2. uses Chatterbox on CUDA for text to speech
3. saves the generated speech as a `.wav` file

The built app is:

- `test1_app.py`

Launcher:

- `run_test1_app.bat`

Generated Python:

```python
"""Single-file Python app generated from test1.cai."""

from __future__ import annotations

import os
from datetime import datetime
from pathlib import Path
import sys


def generate_output_path() -> Path:
    base = datetime.now().strftime("speech_%Y%m%d_%H%M%S")
    candidate = Path.cwd() / f"{base}.wav"
    counter = 1
    while candidate.exists():
        candidate = Path.cwd() / f"{base}_{counter}.wav"
        counter += 1
    return candidate


def select_device() -> str:
    import torch

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is required for this build but no CUDA device is available")
    return "cuda"


def load_model(device: str):
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")

    from chatterbox.tts import ChatterboxTTS

    return ChatterboxTTS.from_pretrained(device=device)


def synthesize_to_file(phrase: str, output_path: Path) -> None:
    import torchaudio as ta

    device = select_device()
    print(f"Loading Chatterbox model on {device}...", flush=True)
    model = load_model(device)

    print("Generating audio...", flush=True)
    wav = model.generate(phrase)

    print("Saving WAV file...", flush=True)
    ta.save(str(output_path), wav, model.sr)


def main() -> int:
    print("Chatterbox text to speech", flush=True)
    phrase = input("Enter phrase: ").strip()

    if not phrase:
        print("Phrase cannot be empty", flush=True)
        return 1

    output_path = generate_output_path()

    try:
        synthesize_to_file(phrase, output_path)
    except ModuleNotFoundError:
        print("Chatterbox is not installed or failed to load", flush=True)
        return 1
    except KeyboardInterrupt:
        print("Generation cancelled", flush=True)
        return 1
    except Exception as exc:
        print(f"Failed to generate or save audio: {exc}", flush=True)
        return 1

    print("Saved audio file:", flush=True)
    print(output_path, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## Why This Example Matters

`test1.cai` is the first example in this repo that defines a real tool instead of a toy hello world script.

It demonstrates:

- explicit library requirements in `constraints:`
- explicit hardware requirements in `constraints:`
- file generation behavior
- runtime error handling

## Key CAI Ideas In This Example

`test1.cai` declares:

- local-only execution
- Chatterbox standard on CUDA
- no network access
- single-file Python output
- saved WAV output

It also includes failure cases for:

- empty input
- missing Chatterbox
- generation failure
- save failure

## Step 1: Preprocess It

Use:

```bat
cai_build.bat test1.cai
```

This writes the flattened design to `build.cai`.

## Step 2: Check It

Ask the agent:

```text
check test1.cai
```

The design check should confirm:

- the goal is clear
- the constraints are coherent
- the output contract is explicit
- the Chatterbox runtime assumptions are acceptable

## Step 3: Build It

Ask the agent:

```text
build test1.cai
```

Or when the CAI changes:

```text
rebuild test1.cai
```

The agent should:

1. preprocess `test1.cai`
2. read `build.cai`
3. generate `test1_app.py`
4. validate the script in the repo-local environment

## Running The App

Use:

```bat
run_test1_app.bat
```

Expected flow:

1. enter a phrase
2. the app loads Chatterbox on CUDA
3. it generates speech
4. it saves a timestamped WAV file

## What To Learn From This Example

Use `test1.cai` to learn how CAI can express:

- GPU requirements
- strict library usage
- output file creation
- a real single-file utility build

This is a good template for other generate-a-file applications.
