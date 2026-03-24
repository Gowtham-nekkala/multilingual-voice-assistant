# 🎙️ Offline Bilingual Voice Assistant (English + Telugu)

A fully offline, GPU-accelerated bilingual voice assistant that understands and responds in both **English** and **Telugu**. Built with a fine-tuned Phi-3 Mini language model, Google Speech-to-Text, and deep_translator — supporting seamless mid-conversation language switching.

---

## 📌 Table of Contents

- [Demo](#-demo)
- [Features](#-features)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Model Setup](#-model-setup)
- [Usage](#-usage)
- [How It Works](#-how-it-works)
- [Known Limitations](#-known-limitations)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

- 🎤 **Voice input** in English or Telugu — no typing needed
- 🔁 **Mid-conversation language switching** — speak English one turn, Telugu the next
- 🧠 **Fine-tuned Phi-3 Mini** (4-bit quantized) for fast, GPU-accelerated responses
- 🌐 **Dual-pass Google STT** (te-IN + en-IN) with intelligent language arbitration
- 🔤 **Smart language detection** using English word ratio scoring on romanized STT output
- 🔊 **Text-to-speech output** via gTTS in the detected language
- 🌍 **Translation layer** (English ↔ Telugu) via deep_translator with chunk splitting for long responses
- ⚡ **4-bit quantization + LoRA adapter** for low VRAM usage
- 🔇 **One-time mic calibration** for consistent performance across language switches

---

## 🏗️ Architecture

```
Microphone Input
      │
      ▼
┌─────────────────────────────┐
│     Google STT (Dual Pass)  │
│  ┌──────────┐ ┌──────────┐  │
│  │  te-IN   │ │  en-IN   │  │
│  └──────────┘ └──────────┘  │
└─────────────────────────────┘
      │
      ▼
┌─────────────────────────────┐
│   Language Arbitration      │
│  English Word Ratio Scorer  │
│  (is_real_english on en-IN) │
└─────────────────────────────┘
      │
      ├── Telugu detected ──► Translate TE→EN (deep_translator)
      │                               │
      └── English detected ───────────┤
                                      ▼
                          ┌───────────────────────┐
                          │   Phi-3 Mini (4-bit)  │
                          │   + LoRA Adapter       │
                          └───────────────────────┘
                                      │
                                      ▼
                          ┌───────────────────────┐
                          │  Translate EN→TE       │
                          │  (if Telugu turn)      │
                          └───────────────────────┘
                                      │
                                      ▼
                              gTTS → Audio Output
```

---

## 📁 Project Structure

```
multilingual-voice-assistant/
│
├── app.py                        # Main entry point — conversation loop
│
├── modules/
│   ├── speech_to_text.py         # Dual-pass Google STT + language arbitration
│   ├── text_to_speech.py         # gTTS text-to-speech output
│   ├── ai_engine.py              # Phi-3 Mini model loading + response generation
│   ├── translate.py              # EN↔TE translation with chunk splitting
│   ├── language_detect.py        # Standalone language detection utility
│   └── noise_reduction.py        # Optional audio noise reduction
│
├── models/
│   ├── phi3_model/
│   │   └── checkpoint-100/       # Your fine-tuned LoRA adapter weights
│   └── (vosk models if kept)
│
├── outputs/                      # Generated audio files (auto-created)
├── offload/                      # Model offload folder for low VRAM
├── requirements.txt
└── README.md
```

---

## 🖥️ Requirements

### Hardware
| Component | Minimum | Recommended |
|-----------|---------|-------------|
| GPU | 4GB VRAM (NVIDIA) | 8GB+ VRAM |
| RAM | 8GB | 16GB |
| Storage | 10GB free | 20GB free |
| OS | Windows 10/11 | Windows 11 |

### Software
- Python 3.10
- CUDA 11.8+ (for GPU acceleration)
- Internet connection (for Google STT and translation — STT/translation calls only)

---

## 🔧 Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/multilingual-voice-assistant.git
cd multilingual-voice-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv310
venv310\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create output directory

```bash
mkdir outputs
mkdir offload
```

---

## 🧠 Model Setup

This project uses a **fine-tuned LoRA adapter** on top of `microsoft/phi-3-mini-4k-instruct`. The base model downloads automatically from HuggingFace on first run.

### Download the Fine-tuned Adapter

The LoRA adapter weights are hosted on Google Drive:

📁 **[Download Phi-3 Adapter (Google Drive)](https://drive.google.com/drive/folders/1IT9mYLF6yPw6yfQngM1r-2hfAQ1X6fVj?usp=drive_link)**

#### Option A — Download manually
1. Open the link above
2. Download the folder contents
3. Place them at `models/phi3_model/checkpoint-100/`

#### Option B — Download via `gdown` (recommended)

```bash
pip install gdown

# Download the entire model folder
gdown --folder https://drive.google.com/drive/folders/1IT9mYLF6yPw6yfQngM1r-2hfAQ1X6fVj?usp=drive_link -O models/phi3_model/checkpoint-100/
```

### Expected folder structure after download

```
models/
└── phi3_model/
    └── checkpoint-100/
        ├── adapter_config.json
        ├── adapter_model.safetensors
        └── tokenizer.json              (optional)
```

> **Note:** The base model `microsoft/phi-3-mini-4k-instruct` (~7GB) will be downloaded automatically from HuggingFace on first run.

---

## 🚀 Usage

### Run the assistant

```bash
python app.py
```

### What to expect

```
🔄 Loading Phi-3 with GPU optimization...
⚡ Using device: cuda
✅ GPU Model + Adapter Loaded Successfully!

🚀 Offline Bilingual Voice Assistant Started (EN + TE)

🎤 Calibrating mic (one time)...
✅ Mic calibrated (energy threshold: 312)

🎤 Speak now...
🔄 Recognizing...
   [te-IN]: భారతదేశ ప్రధానమంత్రి ఎవరు
   [en-IN]: Bharat Desh Ka Pradhanmantri
   [english word ratio]: 0/4 = 0.00
📝 Recognized (Telugu): భారతదేశ ప్రధానమంత్రి ఎవరు
🌐 Detected Language: te
🤖 Response: నరేంద్ర మోదీ భారతదేశ ప్రధానమంత్రి.
🔊 Saved: outputs/output_20260101_120000.mp3
```

### Language switching

You can freely switch between English and Telugu at any turn — the assistant detects each utterance independently:

```
Turn 1: "Tell me about India"           → Detected: English → Responds in English
Turn 2: "భారతదేశ రాజధాని ఏమిటి"         → Detected: Telugu  → Responds in Telugu
Turn 3: "What is the population?"       → Detected: English → Responds in English
```

---

## ⚙️ How It Works

### Language Detection Strategy

The biggest challenge in a bilingual Telugu+English assistant is that Google's `te-IN` STT model **always outputs Telugu Unicode** — even for English speech (it transliterates it). So comparing the two outputs directly is unreliable.

The solution: **only analyze the `en-IN` transcription** using an English word ratio scorer.

- If `en-IN` output contains ≥35% real English words → English
- Otherwise → Telugu (trust the `te-IN` Unicode output)

This works because when you speak Telugu, `en-IN` returns phonetic gibberish or Hindi-sounding words (`"Bharat Desh Ka Pradhanmantri"`) — none of which match real English vocabulary.

### Translation Chunk Splitting

`deep_translator` has a ~500 character limit per request. Since Phi-3 responses can be long, the translation layer automatically splits on sentence boundaries, translates each chunk, and rejoins them — preventing `TranslationNotFound` errors.

### 4-bit Quantization

Phi-3 Mini is loaded with 4-bit NF4 quantization via `bitsandbytes`, reducing VRAM usage from ~14GB (full precision) to ~4GB, making it runnable on consumer GPUs.

---

## ⚠️ Known Limitations

- **Google STT requires internet** — speech recognition makes online API calls to Google
- **Translation requires internet** — `deep_translator` uses Google Translate API
- **Short utterances may fail** — very short inputs (1–2 words) can be misclassified or dropped
- **Accent sensitivity** — heavy regional accents may reduce STT accuracy
- **Phi-3 response quality** depends on your fine-tuning data quality
- **Windows only** (currently) — `text_to_speech.py` uses `os.system("start ...")` for playback

---

## 📦 requirements.txt

```
torch>=2.1.0
transformers>=4.40.0
peft>=0.9.0
bitsandbytes>=0.43.0
accelerate>=0.27.0
SpeechRecognition>=3.10.0
sounddevice>=0.4.6
gTTS>=2.5.0
deep-translator>=1.11.4
lingua-language-detector>=2.0.0
noisereduce>=3.0.0
numpy>=1.24.0
```

---

## 🤝 Contributing

Contributions are welcome! If you find a bug or want to add a feature:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add your feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgements

- [Microsoft Phi-3](https://huggingface.co/microsoft/phi-3-mini-4k-instruct) — base language model
- [Google Speech Recognition](https://cloud.google.com/speech-to-text) — STT engine
- [gTTS](https://gtts.readthedocs.io/) — text to speech
- [deep-translator](https://github.com/nidhaloff/deep-translator) — translation
- [HuggingFace Transformers](https://huggingface.co/docs/transformers) — model loading and inference
- [PEFT](https://github.com/huggingface/peft) — LoRA adapter support
