# 🚀 AstraGen AI: Multimodal Text-to-Video Framework

**AstraGen AI** is an intelligent end-to-end pipeline designed to bridge the gap between imagination and digital cinema. By leveraging Large Language Models (LLMs) and Generative Diffusion models, it automates the entire video production process—from scriptwriting to final rendering—in under 60 seconds.

---

## 🌟 Key Features
- **🤖 Narrative Intelligence:** Uses LLMs to expand simple prompts into structured, multi-scene storyboards.
- **🎨 Visual Synthesis:** Generates high-fidelity, original AI imagery for every scene via Diffusion APIs.
- **🎬 Automated Composition:** Seamlessly stitches images and text overlays into professional MP4 files using the MoviePy engine.
- **⚡ Lightweight & Fast:** Built on **FastAPI**, requiring zero high-end local GPU resources.
- **🛡️ Smart Resilience:** Integrated retry logic to handle API latencies and ensure 100% completion.

---

## 🛠️ Tech Stack
| Layer | Technology |
| :--- | :--- |
| **Language** | Python 3.10+ |
| **Backend** | FastAPI / Uvicorn |
| **Generative Text** | OpenAI / LLM API |
| **Generative Image** | Pollinations AI (Stable Diffusion) |
| **Video Engine** | MoviePy |
| **UI/UX** | HTML5 / CSS3 / JavaScript |

---

## ⚙️ How It Works (The Pipeline)
1. **User Input:** Enter a creative prompt (e.g., *"A futuristic colony on Mars"*).
2. **Scripting:** The **Narrative Module** generates a logical 3-scene script.
3. **Synthesis:** The **Image Module** generates 3 unique AI images matching the script.
4. **Rendering:** The **Composition Engine** overlays subtitles and renders the final `.mp4` file.
5. **Output:** Download or preview your cinematic creation instantly!

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone [https://github.com/PriyanshiTrikoti/AstraGen-AI.git](https://github.com/PriyanshiTrikoti/AstraGen-AI.git)
cd AstraGen-AI
