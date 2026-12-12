<div align="center">

<img src="./assets/hero-banner.svg" alt="Archit Anand — AI/ML Engineer & Full-Stack Developer" width="100%" />

<br />

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=19&duration=3200&pause=900&color=00F5D4&center=true&vCenter=true&width=780&lines=%3E+Fine-Tuning+Transformers+with+LoRA+%26+PEFT;%3E+Building+Conversational+RAG+%26+Agentic+AI+Pipelines;%3E+Training+PyTorch+CNNs+%26+Predictive+Cloud+Scalers;%3E+Shipping+End-to-End+ML+Apps+with+Django%2C+React+%26+Streamlit" alt="Dynamic Role Typing" />

<br />

<a href="https://www.linkedin.com/in/archit-anand8986" target="_blank">
  <img src="https://img.shields.io/badge/LinkedIn-Connect_with_Archit-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
</a>
<a href="https://github.com/architanand8986?tab=repositories" target="_blank">
  <img src="https://img.shields.io/badge/Repositories-36_Public-181717?style=for-the-badge&logo=github&logoColor=00F5D4" alt="Repositories" />
</a>
<a href="mailto:archit8986@gmail.com" target="_blank">
  <img src="https://img.shields.io/badge/Email-archit8986%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
</a>
<img src="https://komarev.com/ghpvc/?username=architanand8986&color=00F5D4&style=for-the-badge&label=PROFILE+VIEWS" alt="Profile Views" />

</div>

<br />

<div align="center">
  <img src="./assets/neural-divider.svg" alt="divider" width="100%" />
</div>

<br />

## `01 // SYSTEM_IDENTITY & TERMINAL`

<div align="center">
  <img src="./assets/terminal-bio.svg" alt="Archit Anand Terminal Neofetch" width="100%" />
</div>

<details>
<summary><b>⚡ Inspect Runtime Profile &nbsp;<code>archit_anand.py</code>&nbsp; (Click to Expand)</b></summary>
<br />

```python
from dataclasses import dataclass, field
from typing import List, Dict

@dataclass
class ArchitAnand:
    name: str = "Archit Anand"
    handle: str = "@architanand8986"
    pronouns: str = "He/Him"
    linkedin: str = "https://www.linkedin.com/in/archit-anand8986"

    core_domains: List[str] = field(default_factory=lambda: [
        "LLM Fine-Tuning (PEFT / LoRA)",
        "Conversational RAG & Vector Search",
        "Computer Vision (PyTorch CNNs)",
        "Predictive Cloud Auto-Scaling",
        "Full-Stack ML Deployment"
    ])

    benchmarks: Dict[str, str] = field(default_factory=lambda: {
        "T5-small + LoRA Summarizer": "ROUGE-1: 34.02 | ROUGE-2: 14.61 | ROUGE-L: 24.86",
        "CIFAR-10 PyTorch CNN": "83% Test Accuracy (TrivialAugmentWide + ReduceLROnPlateau)",
        "MNIST ANN vs CNN": "ANN: 91% -> CNN: 98% Accuracy",
        "Cloud AI Auto-Scaler": "10-min sliding window CPU forecast (1-min intervals) on K8s"
    })

    def collaborate(self) -> str:
        return "Open to AI/ML engineering, GenAI research, and open-source collaborations!"
```

</details>

<br />

<div align="center">
  <img src="./assets/neural-divider.svg" alt="divider" width="100%" />
</div>

<br />

## `02 // ML & FINE-TUNING ARCHITECTURE`

<div align="center">
  <img src="./assets/ml-pipeline.svg" alt="End-to-End AI/ML and Fine-Tuning Architecture" width="100%" />
</div>

<br />

<div align="center">
  <img src="./assets/neural-divider.svg" alt="divider" width="100%" />
</div>

<br />

## `03 // FLAGSHIP AI, ML & FINE-TUNING PROJECTS`

<table>
<tr>
<td width="50%" valign="top">

### 🧬 **Finetuned T5-small for Text Summarization**
<img src="https://img.shields.io/badge/LoRA_%2F_PEFT-00F5D4?style=flat-square&logo=huggingface&logoColor=000" /> <img src="https://img.shields.io/badge/T5--small-38BDF8?style=flat-square" /> <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" /> <img src="https://img.shields.io/github/stars/architanand8986/Finetuned-T5-small-for-Text-Summarization?style=flat-square&color=FBBF24" />

Parameter-efficient abstractive summarization fine-tuning **`T5-small`** with **Low-Rank Adaptation (LoRA)** to slash trainable parameters and memory overhead while keeping adapter-only inference fast.

| Metric | Score |
|:---|:---:|
| **ROUGE-1** | `34.02` |
| **ROUGE-2** | `14.61` |
| **ROUGE-L** | `24.86` |

<details>
<summary><b>Architecture & Deployment</b></summary>

- Built with **Hugging Face `transformers`**, **`peft`**, **`accelerate`**, **`datasets`**, and **`evaluate`**
- Lightweight LoRA adapter weights (`t5-lora-summarization`) loaded cleanly via `inference.py`
- Deployed interactively on Streamlit Cloud

</details>

🔗 [**Repository**](https://github.com/architanand8986/Finetuned-T5-small-for-Text-Summarization) &nbsp;•&nbsp; 🚀 [**Live Streamlit App**](https://finetuned-t5-small-for-text-summarization-avaz6v29rrkn4bctyjs4.streamlit.app/)

</td>
<td width="50%" valign="top">

### 📚 **PDFTalk — Conversational RAG (LangChain)**
<img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" /> <img src="https://img.shields.io/badge/ChromaDB-A78BFA?style=flat-square" /> <img src="https://img.shields.io/badge/Groq_LLM-F472B6?style=flat-square" /> <img src="https://img.shields.io/github/stars/architanand8986/PDFTalk-Conversational-RAG-using-Langchain?style=flat-square&color=FBBF24" />

Multi-document **Conversational Retrieval-Augmented Generation (RAG)** system enabling real-time Q&A across uploaded PDFs with persistent per-session conversation memory.

- 📄 **Ingestion:** Multi-PDF parsing, recursive chunking & vector indexing
- 🧠 **Retrieval:** **HuggingFace Embeddings** + **ChromaDB** semantic store
- ⚡ **Inference:** Ultra-low-latency generation via **Groq API** + **Streamlit** UI

<details>
<summary><b>Pipeline Flow</b></summary>

1. Upload one or more PDFs in Streamlit
2. Embed & index chunks into ChromaDB
3. History-aware retriever reformulates follow-up questions with chat context
4. Groq LLM synthesizes grounded answers

</details>

🔗 [**Repository**](https://github.com/architanand8986/PDFTalk-Conversational-RAG-using-Langchain) &nbsp;•&nbsp; 🚀 [**Live Streamlit App**](https://pdftalk-conversational-rag-using-langchain-8pyyc7gkupynhn9znzl.streamlit.app/)

</td>
</tr>

<tr>
<td width="50%" valign="top">

### ☁️ **AI-Based Cloud Resource Auto-Scaling System**
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" /> <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" /> <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white" /> <img src="https://img.shields.io/github/stars/architanand8986/AI-Based-Cloud-Resource-Auto-Scaling-System?style=flat-square&color=FBBF24" />

Proactive AI-driven cloud scheduler forecasting server CPU utilization across a **10-minute sliding window at 1-minute intervals** to trigger dynamic scale-up/scale-down policies.

- 📈 **Predictive Core:** Trained on historical + real-time telemetry (`PyTorch`, `scikit-learn`, `psutil`)
- 🐳 **Containerized:** Separate Docker images for server & AI predictor hosted on Docker Hub
- ☸️ **Orchestration:** Live dynamic scaling on a Kubernetes cluster

🔗 [**Repository**](https://github.com/architanand8986/AI-Based-Cloud-Resource-Auto-Scaling-System)

</td>
<td width="50%" valign="top">

### 🧠 **Pdf_chat — Full-Stack RAG Web Platform**
<img src="https://img.shields.io/badge/Django_4.2-092E20?style=flat-square&logo=django&logoColor=white" /> <img src="https://img.shields.io/badge/FAISS-00F5D4?style=flat-square" /> <img src="https://img.shields.io/badge/Groq_Llama3-F472B6?style=flat-square" /> <img src="https://img.shields.io/github/stars/architanand8986/Pdf_chat?style=flat-square&color=FBBF24" />

Production-structured **Django + RAG** web application for uploading, managing, and chatting with PDF documents using **FAISS** vector search and **Groq (`llama3` / Mixtral)**.

- 🔍 **Vector Search:** `sentence-transformers` embeddings indexed with **FAISS**
- 🗄️ **Backend & Auth:** Django 4.2 + SQLite document status & chat persistence
- 🎨 **Frontend:** Responsive Bootstrap 5 real-time chat interface

🔗 [**Repository**](https://github.com/architanand8986/Pdf_chat)

</td>
</tr>

<tr>
<td width="50%" valign="top">

### 👁️ **CIFAR-10 Image Classification CNN**
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" /> <img src="https://img.shields.io/badge/CNN-38BDF8?style=flat-square" /> <img src="https://img.shields.io/badge/Test_Acc-83%25-00F5D4?style=flat-square" /> <img src="https://img.shields.io/github/stars/architanand8986/Image-Classification-Model-using-CNN?style=flat-square&color=FBBF24" />

Deep Convolutional Neural Network trained on **60,000 CIFAR-10 images** across 10 classes using modern regularization and dynamic scheduling.

- 🎨 **Augmentation:** `TrivialAugmentWide` to combat overfitting
- 📉 **Optimization:** Adam (`lr=0.001`), `ReduceLROnPlateau` & Early Stopping
- 📊 **Results:** `78%` Train Accuracy → **`83%` Test Accuracy** + Confusion Matrix analysis

🔗 [**Repository**](https://github.com/architanand8986/Image-Classification-Model-using-CNN)

</td>
<td width="50%" valign="top">

### 🔢 **MNIST Digit Recognition — ANN vs CNN**
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" /> <img src="https://img.shields.io/badge/ANN-91%25-94A3B8?style=flat-square" /> <img src="https://img.shields.io/badge/CNN-98%25-00F5D4?style=flat-square" /> <img src="https://img.shields.io/github/stars/architanand8986/MNIST-Handwritten-Digit-Recognition?style=flat-square&color=FBBF24" />

Controlled comparative deep learning benchmark on **70,000 MNIST handwritten digit images** evaluating spatial feature extraction.

- 🧪 **ANN Baseline:** `91%` accuracy
- 🏆 **CNN Architecture:** **`98%` accuracy** (+7% gain via convolutional spatial invariance)
- 🔬 Evaluated with `torchmetrics`, `mlxtend`, and side-by-side Confusion Matrices

🔗 [**Repository**](https://github.com/architanand8986/MNIST-Handwritten-Digit-Recognition)

</td>
</tr>

<tr>
<td width="50%" valign="top">

### ⚙️ **AutoML-WebLab (Django + scikit-learn)**
<img src="https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white" /> <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" /> <img src="https://img.shields.io/badge/Bootstrap-7952B3?style=flat-square&logo=bootstrap&logoColor=white" /> <img src="https://img.shields.io/github/stars/architanand8986/AutoML-WebLab?style=flat-square&color=FBBF24" />

No-code **AutoML web workbench** allowing users to upload CSV datasets, train ML models (Linear/Logistic Regression, Decision Tree, SVM), inspect live evaluation metrics, and download trained artifacts.

🔗 [**Repository**](https://github.com/architanand8986/AutoML-WebLab)

</td>
<td width="50%" valign="top">

### ⚡ **LLM Chat & VocalFlow Voice-AI**
<img src="https://img.shields.io/badge/React_19-61DAFB?style=flat-square&logo=react&logoColor=000" /> <img src="https://img.shields.io/badge/Electron-47848F?style=flat-square&logo=electron&logoColor=white" /> <img src="https://img.shields.io/badge/Deepgram_ASR-13EF93?style=flat-square" /> <img src="https://img.shields.io/badge/Groq_SDK-F472B6?style=flat-square" />

Two high-speed AI interfaces powered by **Groq LPU**:
- 💬 **LLM Chat:** Streaming multi-model React + Tailwind + Vite chat UI with persistent history — [**Live on Vercel**](https://llm-chat-mu.vercel.app/)
- 🎙️ **VocalFlow-Windows:** System-tray dictation app using **Deepgram WebSocket streaming ASR** + **Groq post-processing** (code-mix Hinglish/Tanglish transliteration, grammar & translation)

🔗 [**LLM Chat**](https://github.com/architanand8986/llm_chat) &nbsp;•&nbsp; 🔗 [**VocalFlow-Windows**](https://github.com/architanand8986/VocalFlow-Windows)

</td>
</tr>
</table>

<details>
<summary><b>🗂️ More Projects — Agents, NLP, Algorithms & Full-Stack (Click to Expand)</b></summary>
<br />

| Project | Domain | Stack | Highlights |
|:---|:---|:---|:---|
| [**Reddit-User-Persona-Analyser**](https://github.com/architanand8986/Reddit-User-Persona-Analyser) | LLM Agents / NLP | `Python` `LangChain` `Groq` `Pydantic` | Scrapes Reddit posts/comments and generates cited structured behavioral personas |
| [**My-Portfolio**](https://github.com/architanand8986/My-Portfolio) ⭐ 5 | Frontend | `React 19` `Vite 7` `Tailwind CSS 4` | Personal developer portfolio with modern SPA routing |
| [**CPU-Scheduling-Algorithm**](https://github.com/architanand8986/CPU-Scheduling-Algorithm) ⭐ 1 | Systems / OS | `C++` `Python` `Tkinter` | Implementation of 7 CPU scheduling algorithms with interactive GUI |
| [**Sorting_Algorithm_Visualizer**](https://github.com/architanand8986/Sorting_Algorithm_Visualizer) ⭐ 2 | Algorithms | `Python` `Pygame` | Real-time step-by-step animated sorting visualizer |
| [**Heart-Diseases-Prediction**](https://github.com/architanand8986/Heart-Diseases-Prediction) ⭐ 1 | Classical ML | `Python` `scikit-learn` `Jupyter` | Logistic regression cardiac risk probability scoring |
| [**Job-Portal**](https://github.com/architanand8986/Job-Portal) | Backend | `Java` | Full-stack job portal web application |
| [**Amazon_Price_Tracker**](https://github.com/architanand8986/Amazon_Price_Tracker) ⭐ 1 | Web / Data Viz | `Python` `HTML` | Automated price history tracking with trend visualization |

</details>

<br />

<div align="center">
  <img src="./assets/neural-divider.svg" alt="divider" width="100%" />
</div>

<br />

## `04 // COMPLETE TECH STACK MATRIX`

<div align="center">

#### **Core Languages**
<p>
  <img src="https://skillicons.dev/icons?i=python,cpp,java,js,ts,html,css" alt="Languages" />
</p>

#### **AI / LLM Fine-Tuning / RAG / Deep Learning**
<p>
  <img src="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn,opencv" alt="ML Icons" />
</p>
<p>
  <img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" />
  <img src="https://img.shields.io/badge/PEFT_%2F_LoRA-00F5D4?style=for-the-badge&logoColor=black" />
  <img src="https://img.shields.io/badge/Transformers-FF6F00?style=for-the-badge&logo=huggingface&logoColor=white" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" />
  <img src="https://img.shields.io/badge/ChromaDB-A78BFA?style=for-the-badge" />
  <img src="https://img.shields.io/badge/FAISS-0467DF?style=for-the-badge&logo=meta&logoColor=white" />
  <img src="https://img.shields.io/badge/Groq_LPU-F55036?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Deepgram_ASR-13EF93?style=for-the-badge&logoColor=black" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas_%26_NumPy-150458?style=for-the-badge&logo=pandas&logoColor=white" />
</p>

#### **Web, Desktop & Cloud Infrastructure**
<p>
  <img src="https://skillicons.dev/icons?i=django,react,vite,tailwind,bootstrap,nodejs,electron,docker,kubernetes,git,github,linux,vscode,vercel" alt="Web & Infra Icons" />
</p>

</div>

<br />

<div align="center">
  <img src="./assets/neural-divider.svg" alt="divider" width="100%" />
</div>

<br />

## `05 // LIVE GITHUB TELEMETRY`

<div align="center">

<img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=architanand8986&theme=tokyonight" width="96%" alt="GitHub Contribution Timeline" />

<br /><br />

<img height="175" src="https://github-readme-stats.vercel.app/api?username=architanand8986&show_icons=true&theme=tokyonight&hide_border=true&include_all_commits=true&count_private=true&title_color=00F5D4&icon_color=A78BFA&text_color=E2E8F0&bg_color=0D1117" alt="GitHub Stats" />
&nbsp;
<img height="175" src="https://github-readme-stats.vercel.app/api/top-langs/?username=architanand8986&layout=compact&theme=tokyonight&hide_border=true&langs_count=8&title_color=00F5D4&text_color=E2E8F0&bg_color=0D1117" alt="Top Languages" />

<br /><br />

<img src="https://github-readme-streak-stats.herokuapp.com/?user=architanand8986&theme=tokyonight&hide_border=true&background=0D1117&ring=00F5D4&fire=A78BFA&currStreakLabel=00F5D4" alt="GitHub Streak" />

</div>

<br />

<div align="center">
  <img src="./assets/neural-divider.svg" alt="divider" width="100%" />
</div>

<br />

## `06 // CONNECT & COLLABORATE`

<div align="center">

If you're building with **LLMs, Fine-Tuning, RAG, Computer Vision, or Cloud-Native AI** — let's connect and ship something ambitious.

<br />

<a href="https://www.linkedin.com/in/archit-anand8986" target="_blank">
  <img src="https://img.shields.io/badge/LinkedIn-Archit_Anand-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
</a>
<a href="https://github.com/architanand8986" target="_blank">
  <img src="https://img.shields.io/badge/GitHub-architanand8986-181717?style=for-the-badge&logo=github&logoColor=00F5D4" alt="GitHub" />
</a>
<a href="mailto:archit8986@gmail.com" target="_blank">
  <img src="https://img.shields.io/badge/Gmail-archit8986%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
</a>

<br /><br />

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0D1117,50:1E1B4B,100:00F5D4&height=120&section=footer&text=Built%20by%20Archit%20Anand%20%E2%80%A2%20AI%2FML%20%26%20Systems&fontSize=16&fontColor=E2E8F0&fontAlignY=72&animation=twinkling" width="100%" alt="Animated Wave Footer" />

</div>
