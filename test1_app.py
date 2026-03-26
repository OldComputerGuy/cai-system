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
