# Tutorial: Test2 Whisper Microphone Transcription

## Purpose

This tutorial explains [test2.cai](./test2.cai), a CAI app that builds a local microphone transcription tool.

It is the most advanced example currently in the repo.

## Source File

The source design is:

- `test2.cai`

## CAI Source

```text
@system "python"

goal:
    build a local command line app where the user records microphone input and whisper on CUDA transcribes the speech into text that can be saved to disk

constraints:
    must run locally
    must use whisper on CUDA for speech to text
    no network access
    output text must be saved as a txt file
    generated application must be a single python file

output:
    language: python
    format: single file
    must_run: true

strict: true

state:
    transcript_text = ""
    output_path = ""
    recording_active = false
    save_requested = false
    app_running = true

main()
{
    print "Whisper microphone transcription"
    print "Press Space to start recording"
    print "Press Space again to stop recording and transcribe"
    print "Press Esc to save transcript and exit"

    set output_path = generate a safe txt filename in the current directory based on the current date and time

    initialize whisper speech to text engine on CUDA

    if whisper is unavailable
    {
        print "Whisper is not installed or failed to load"
        exit
    }

    initialize microphone input

    if microphone is unavailable
    {
        print "Microphone is not available"
        exit
    }

    initialize keyboard listener for Space and Esc

    if keyboard input is unavailable
    {
        print "Keyboard control is not available"
        exit
    }

    loop while (app_running == true)
    {
        wait for keyboard event

        if key is Space and recording_active == false
        {
            start microphone capture
            set recording_active = true
            print "Recording started"
        }

        if key is Space and recording_active == true
        {
            stop microphone capture
            set recording_active = false
            print "Recording stopped"

            transcribe captured audio using whisper on CUDA

            if transcription fails
            {
                print "Failed to transcribe audio"
            }
            else
            {
                append transcribed text to transcript_text with a newline separator if transcript_text is not empty
                print "Transcript updated"
                print transcript_text
            }
        }

        if key is Esc
        {
            if recording_active == true
            {
                stop microphone capture
                set recording_active = false
            }

            set save_requested = true
            set app_running = false
        }
    }

    if save_requested
    {
        save transcript_text to output_path as plain text

        if save fails
        {
            print "Failed to save text file"
            exit
        }

        print "Saved transcript file:"
        print output_path
    }
}
```

## What It Builds

This app:

1. waits for keyboard control
2. starts microphone recording on `Space`
3. stops recording and transcribes on `Space`
4. saves the accumulated transcript on `Esc`

The built app is:

- `test2_app.py`

Launcher:

- `run_test2_app.bat`

Generated Python:

```python
"""Single-file Python app generated from test2.cai."""

from __future__ import annotations

import msvcrt
import os
from datetime import datetime
from pathlib import Path
import sys
from typing import List

import numpy as np
import sounddevice as sd


SAMPLE_RATE = 16_000
CHANNELS = 1


def generate_output_path() -> Path:
    base = datetime.now().strftime("transcript_%Y%m%d_%H%M%S")
    candidate = Path.cwd() / f"{base}.txt"
    counter = 1
    while candidate.exists():
        candidate = Path.cwd() / f"{base}_{counter}.txt"
        counter += 1
    return candidate


def find_local_whisper_model() -> Path:
    cache_root = Path.home() / ".cache" / "huggingface" / "hub" / "models--Systran--faster-whisper-small" / "snapshots"
    if not cache_root.exists():
        raise RuntimeError("Local Whisper model cache was not found")

    snapshots = [path for path in cache_root.iterdir() if path.is_dir()]
    if not snapshots:
        raise RuntimeError("No local Whisper model snapshot is available")

    snapshots.sort(key=lambda path: path.stat().st_mtime, reverse=True)
    return snapshots[0]


def load_whisper_model():
    import torch
    from faster_whisper import WhisperModel

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is required for this build but no CUDA device is available")

    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    model_path = find_local_whisper_model()
    return WhisperModel(
        str(model_path),
        device="cuda",
        compute_type="float16",
        local_files_only=True,
    )


class AudioRecorder:
    def __init__(self, sample_rate: int = SAMPLE_RATE, channels: int = CHANNELS):
        self.sample_rate = sample_rate
        self.channels = channels
        self.frames: List[np.ndarray] = []
        self.stream: sd.InputStream | None = None

    def _callback(self, indata, frames, time, status) -> None:
        if status:
            print(f"Audio warning: {status}", flush=True)
        self.frames.append(indata.copy())

    def start(self) -> None:
        self.frames = []
        self.stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=self.channels,
            dtype="float32",
            callback=self._callback,
        )
        self.stream.start()

    def stop(self) -> np.ndarray:
        if self.stream is None:
            return np.empty((0,), dtype=np.float32)

        self.stream.stop()
        self.stream.close()
        self.stream = None

        if not self.frames:
            return np.empty((0,), dtype=np.float32)

        audio = np.concatenate(self.frames, axis=0)
        return np.squeeze(audio).astype(np.float32)


def transcribe_audio(model, audio: np.ndarray) -> str:
    if audio.size == 0:
        return ""

    segments, _info = model.transcribe(
        audio,
        language="en",
        task="transcribe",
        vad_filter=True,
        beam_size=5,
    )
    text = " ".join(segment.text.strip() for segment in segments if segment.text.strip())
    return text.strip()


def wait_for_key() -> str:
    while True:
        if msvcrt.kbhit():
            key = msvcrt.getwch()
            if key in (" ", "\x1b"):
                return key


def save_transcript(output_path: Path, transcript_text: str) -> None:
    output_path.write_text(transcript_text, encoding="utf-8")


def main() -> int:
    print("Whisper microphone transcription", flush=True)
    print("Press Space to start recording", flush=True)
    print("Press Space again to stop recording and transcribe", flush=True)
    print("Press Esc to save transcript and exit", flush=True)

    output_path = generate_output_path()

    try:
        print("Loading Whisper model on CUDA...", flush=True)
        model = load_whisper_model()
    except ModuleNotFoundError:
        print("Whisper is not installed or failed to load", flush=True)
        return 1
    except Exception as exc:
        print(f"Whisper is not installed or failed to load: {exc}", flush=True)
        return 1

    try:
        sd.check_input_settings(samplerate=SAMPLE_RATE, channels=CHANNELS, dtype="float32")
    except Exception as exc:
        print(f"Microphone is not available: {exc}", flush=True)
        return 1

    transcript_parts: List[str] = []
    recorder = AudioRecorder()
    recording_active = False
    app_running = True

    while app_running:
        key = wait_for_key()

        if key == " " and not recording_active:
            try:
                recorder.start()
            except Exception as exc:
                print(f"Microphone is not available: {exc}", flush=True)
                return 1
            recording_active = True
            print("Recording started", flush=True)
            continue

        if key == " " and recording_active:
            audio = recorder.stop()
            recording_active = False
            print("Recording stopped", flush=True)

            try:
                text = transcribe_audio(model, audio)
            except KeyboardInterrupt:
                print("Transcription cancelled", flush=True)
                return 1
            except Exception as exc:
                print(f"Failed to transcribe audio: {exc}", flush=True)
                continue

            if text:
                transcript_parts.append(text)
            print("Transcript updated", flush=True)
            print("\\n".join(transcript_parts), flush=True)
            continue

        if key == "\\x1b":
            if recording_active:
                recorder.stop()
                recording_active = False
            app_running = False

    transcript_text = "\\n".join(transcript_parts)

    try:
        save_transcript(output_path, transcript_text)
    except Exception as exc:
        print(f"Failed to save text file: {exc}", flush=True)
        return 1

    print("Saved transcript file:", flush=True)
    print(output_path, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## Why This Example Matters

`test2.cai` demonstrates how CAI can describe an interactive stateful application with:

- live microphone input
- keyboard control
- CUDA speech-to-text
- accumulated text state
- saved transcript output

## Key CAI Ideas In This Example

`test2.cai` defines:

- Whisper on CUDA as a hard constraint
- local-only execution
- no network access
- output saved as a `.txt` file
- single-file Python output

It also defines important state:

- `transcript_text`
- `output_path`
- `recording_active`
- `save_requested`
- `app_running`

This makes it a strong example of a CAI app with explicit state and event-driven behavior.

## Step 1: Preprocess It

Use:

```bat
cai_build.bat test2.cai
```

This generates `build.cai`.

## Step 2: Check It

Ask the agent:

```text
check test2.cai
```

The design check should focus on:

- interactive behavior
- keyboard control requirements
- microphone availability
- Whisper CUDA runtime requirements
- save behavior on exit

## Step 3: Build It

Ask the agent:

```text
build test2.cai
```

Or:

```text
rebuild test2.cai
```

The agent should:

1. preprocess `test2.cai`
2. inspect the resulting `build.cai`
3. generate the real single-file Python app
4. validate Whisper loading, CUDA visibility, and mic access where possible

## Running The App

Use:

```bat
run_test2_app.bat
```

Expected flow:

1. launch the app
2. press `Space` to begin recording
3. speak into the microphone
4. press `Space` again to stop and transcribe
5. repeat as needed
6. press `Esc` to save the transcript and exit

## What To Learn From This Example

Use `test2.cai` to learn how CAI can define:

- event-driven input
- stateful runtime behavior
- microphone capture
- offline CUDA transcription
- saving accumulated results to disk

This is the best current example for building an interactive CAI app.
