<div align="center">
  <a href="https://youtu.be/_cz7tu2dnII">
    <img src="https://img.youtube.com/vi/_cz7tu2dnII/0.jpg" alt="Tencent WeMM-Video-2B: Tiny 3.3B Omni AI Destroys Qwen3-Omni 30B Locally!">
  </a>
  <h3>📺 <a href="https://youtu.be/_cz7tu2dnII">Watch the full tutorial on YouTube</a></h3>
</div>

# Tencent WeMM-Video-2B — Local Omni-Modal Video Suite

[![License](https://img.shields.io/badge/License-Apache%202.0-green.svg)](https://huggingface.co/tencent/WeMM-Video-2B)
[![Model Size](https://img.shields.io/badge/Parameters-~3.3B%20Total-07C160.svg)](https://huggingface.co/tencent/WeMM-Video-2B)
[![AVUT Human](https://img.shields.io/badge/AVUT%20Human-80.2%25-00D4FF.svg)](https://arxiv.org/abs/2611.26409)
[![Context](https://img.shields.io/badge/Context-262K%20Tokens-FFD400.svg)](https://github.com/Tencent/WeMM-Video)

> **Tencent WeMM-Video-2B** is an open-source (Apache 2.0) omni-modal video understanding model from Tencent's WeChat Vision team. Combining a 24-layer ViT vision encoder, a 32-layer Whisper audio encoder, and a Qwen3.5 2B text decoder, it simultaneously watches video frames and listens to the original soundtrack in English and Chinese.

---

## 📊 Production Test Workflows

| Workflow | Capability Tested | Input Artifact | Expected Deliverable |
| :--- | :--- | :--- | :--- |
| Off-Screen Event & Foley Auditor | Correlates on-screen visuals with off-camera sounds | Archive video clip with radio soundtrack | Interactive timeline dashboard with timestamps |
| Sarcasm & Tone-Mismatch Detector | Compares spoken words against facial expression | Spoken video clip with vocal inflection | Visual sincerity versus sarcasm breakdown |
| Mute vs. Sound-On Video Auditor | Scores video comprehension with and without audio | Short-form video clip with soundtrack | Dual-pass scorecard with caption recommendations |

---

## ⚡ Quick Start (Windows PowerShell)

### Step 1: Setup Environment & Download Weights
```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1

pip install -U torch torchvision torchaudio transformers accelerate av torchcodec soundfile scipy

hf download tencent/WeMM-Video-2B --local-dir models/WeMM-Video-2B
```

### Step 2: Run Production Pipeline
```powershell
python main.py
```

---

## 🛠️ Practical Use Cases
- 🛡️ **Security & Dashcam Auditing**: Detect glass breaking, sirens, or shouting off-camera and correlate them with exact video timestamps.
- 🩺 **Tone & Sentiment Review**: Spot when a speaker's facial expression or vocal hesitation contradicts their literal transcript.
- ⚡ **Short-Form Mute Optimization**: Test whether Reels and Shorts still make sense on mute and pinpoint where captions are required.
- 📊 **Bilingual Meeting Summaries**: Map presentation slide transitions directly to spoken English or Chinese action items.
- 💳 **Lip-Sync & Speaker Tracking**: Attribute dialogue to visible speakers in multi-person panels using joint audio-visual cues.

---

## 🗺️ Future Feature Roadmap
- 🚀 **AWQ 4-Bit Checkpoint Switch**: Toggle between BF16 and 4.86 GiB AWQ weights via CLI flag.
- 🎛️ **Adaptive FPS Sampling**: Automatically boost frame rate during high-motion segments above the default 2 FPS.
- 🎞️ **Batch Folder Auditing**: Process entire directories of `.mp4` clips into a unified executive summary.
- 🔌 **vLLM & SGLang Server Mode**: Optional OpenAI-compatible serving backend for high-throughput batch runs.

---

**Keywords:** `wemm-video-2b`, `tencent wemm`, `wechat vision`, `local video ai`, `omni-modal video ai`, `qwen3-omni`, `video timestamping`, `whisper encoder`, `vit encoder`, `wemm transformers`, `wemm thinking`, `wemm awq`, `open source video`

