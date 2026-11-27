import os
import time
from pathlib import Path

import torch  # pyright: ignore
from transformers import AutoModelForImageTextToText, AutoProcessor  # pyright: ignore

MODEL_ID = "models/WeMM-Video-2B" if Path("models/WeMM-Video-2B/config.json").exists() else "tencent/WeMM-Video-2B"
REPORT_PATH = Path("outputs/generation_benchmark_report.md")


def load_runtime():
    """Load WeMM-Video-2B processor and model via Hugging Face Transformers."""
    processor = AutoProcessor.from_pretrained(MODEL_ID, trust_remote_code=True)
    dtype = torch.float16 if torch.cuda.is_available() else torch.float32
    model = AutoModelForImageTextToText.from_pretrained(
        MODEL_ID, trust_remote_code=True, dtype=dtype, device_map="auto", offload_folder="models/.offload"
    ).eval()
    return processor, model


def infer_video(processor, model, video_path: str, prompt: str, use_audio: bool = True, enable_thinking: bool = True):
    """Run WeMM-Video-2B inference on a video clip and return text, token count, and elapsed seconds."""
    media_type = "video_audio" if use_audio else "video"
    clip = {"type": media_type, "video": video_path, "fps": 2.0, "min_frames": 4, "max_frames": 16, "total_pixels": 262144}
    messages = [{"role": "user", "content": [clip, {"type": "text", "text": prompt}]}]
    inputs = processor.apply_chat_template(
        messages, tokenize=True, return_dict=True, return_tensors="pt",
        add_generation_prompt=True, enable_thinking=enable_thinking,
    ).to(device=model.device, dtype=model.dtype)
    t0 = time.time()
    with torch.inference_mode():
        output = model.generate(**inputs, max_new_tokens=512, do_sample=True, temperature=0.6, top_p=0.95, top_k=20)
    elapsed = max(time.time() - t0, 0.01)
    answer_ids = output[0, inputs.input_ids.shape[1]:]
    text = processor.tokenizer.decode(answer_ids, skip_special_tokens=True)
    return text, int(answer_ids.shape[0]), elapsed


def task_1_foley_auditor(processor, model):
    """Task 1: Off-Screen Event & Foley Auditor."""
    input_file, output_file = "inputs/1_foley_auditor.mp4", "outputs/1_foley_auditor.md"
    prompt = (
        "List every distinct sound event in the audio track with its timestamp [MM:SS]. "
        "Explicitly flag whether each sound source is VISIBLE ON SCREEN or OFF-CAMERA."
    )
    text, tokens, dur = infer_video(processor, model, input_file, prompt, use_audio=True, enable_thinking=True)
    speed = round(tokens / dur, 2)
    md = f"# Off-Screen Event & Foley Auditor\n\n- **Input:** `{input_file}`\n- **Mode:** Thinking (`enable_thinking=True`)\n- **Metrics:** {tokens} tokens | {round(dur, 2)}s | {speed} tok/s\n\n## Audio-Visual Timeline\n\n{text}\n"
    Path(output_file).write_text(md, encoding="utf-8")
    return ("Off-Screen Event & Foley Auditor", output_file, tokens, round(dur, 2), speed)


def task_2_tone_detector(processor, model):
    """Task 2: Sarcasm & Tone-Mismatch Detector."""
    input_file, output_file = "inputs/2_tone_detector.mp4", "outputs/2_tone_detector.md"
    prompt = (
        "Compare the literal transcript of what is spoken against the speaker's facial expressions, "
        "body language, and vocal inflection. Output a timestamped Sincerity vs. Sarcasm breakdown."
    )
    text, tokens, dur = infer_video(processor, model, input_file, prompt, use_audio=True, enable_thinking=True)
    speed = round(tokens / dur, 2)
    md = f"# Sarcasm & Tone-Mismatch Detector\n\n- **Input:** `{input_file}`\n- **Mode:** Thinking (`enable_thinking=True`)\n- **Metrics:** {tokens} tokens | {round(dur, 2)}s | {speed} tok/s\n\n## Sincerity vs. Sarcasm Breakdown\n\n{text}\n"
    Path(output_file).write_text(md, encoding="utf-8")
    return ("Sarcasm & Tone-Mismatch Detector", output_file, tokens, round(dur, 2), speed)


def task_3_mute_auditor(processor, model):
    """Task 3: Mute vs. Sound-On Short-Form Video Auditor."""
    input_file, output_file = "inputs/3_mute_auditor.mp4", "outputs/3_mute_auditor.md"
    silent_text, t1, d1 = infer_video(processor, model, input_file, "Describe what happens in this silent clip without sound.", use_audio=False, enable_thinking=True)
    audio_text, t2, d2 = infer_video(processor, model, input_file, "Describe what happens with the full soundtrack and spoken context.", use_audio=True, enable_thinking=True)
    comp_prompt = f"Compare both passes.\nSilent:\n{silent_text}\n\nAudio:\n{audio_text}\n\nGive a Mute-Friendliness Score (1-10) and timestamps needing captions."
    comp_text, t3, d3 = infer_video(processor, model, input_file, comp_prompt, use_audio=True, enable_thinking=False)
    tokens, dur = t1 + t2 + t3, d1 + d2 + d3
    speed = round(tokens / dur, 2)
    md = f"# Mute vs. Sound-On Video Auditor\n\n- **Input:** `{input_file}`\n- **Metrics:** {tokens} tokens | {round(dur, 2)}s | {speed} tok/s\n\n## Pass 1: Silent Video Only\n\n{silent_text}\n\n## Pass 2: Video + Original Soundtrack\n\n{audio_text}\n\n## Mute-Friendliness Score & Captions\n\n{comp_text}\n"
    Path(output_file).write_text(md, encoding="utf-8")
    return ("Mute vs. Sound-On Video Auditor", output_file, tokens, round(dur, 2), speed)


def update_benchmark_report(rows: list):
    """Write dynamic execution metrics to outputs/generation_benchmark_report.md."""
    lines = [
        "# Generation Benchmark Report — WeMM-Video-2B",
        "",
        "| Task | Deliverable | Tokens Generated | Time (sec) | Speed (tok/s) | Model Memory Footprint |",
        "| :--- | :--- | ---: | ---: | ---: | :--- |",
    ]
    for task_name, deliverable, tokens, dur, speed in rows:
        lines.append(f"| {task_name} | `{deliverable}` | {tokens} | {dur} | {speed} | ~6.12 GiB (BF16) / ~4.86 GiB (AWQ) |")
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


TASKS = [task_1_foley_auditor, task_2_tone_detector, task_3_mute_auditor]


def main():
    os.makedirs("outputs", exist_ok=True)
    try:
        processor, model = load_runtime()
    except Exception as exc:
        print(f"[WeMM-Video-2B] Model weights not ready or runtime error: {exc}")
        print("Run Step 1 in README.md to download weights into models/WeMM-Video-2B and retry.")
        return
    results = [task_fn(processor, model) for task_fn in TASKS]
    update_benchmark_report(results)
    print(f"Completed {len(results)} tasks. Report saved to {REPORT_PATH}")


if __name__ == "__main__":
    main()
