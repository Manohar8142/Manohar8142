<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=26&duration=2800&pause=700&color=22D3EE&center=true&vCenter=true&width=760&lines=Hi%2C+I'm+Rayavarapu+Manohar+%F0%9F%91%8B;Spawning+agent%3A+manohar.v2+%E2%9C%93;Orchestrating+A2A+%2B+MCP+agent+fleets;Voice+agents+that+answer+the+phone;Guarding+every+tool+call+with+Tool-gate" alt="Typing intro" />

**AI/ML Engineer · Multi-Agent Systems · LLM Orchestration · Voice AI**

[![Ask my agent](https://img.shields.io/badge/🤖_Ask_my_AI_agent-open_an_issue-8A2BE2?style=for-the-badge)](https://github.com/Manohar8142/Manohar8142/issues/new?title=ask%3A+What+has+Manohar+built+with+voice+AI%3F)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-rayavarapu--manohar-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rayavarapu-manohar/)
[![Email](https://img.shields.io/badge/Hire_me-Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:rayavarapumanohar2002@gmail.com)
![Profile views](https://komarev.com/ghpvc/?username=Manohar8142&style=for-the-badge&color=22D3EE&label=agents+visited)

</div>

**Pixel Agents · Claude Code** — a recording of agents exploring my public repositories, not live activity.

![Pixel Agents recording: agents moving in an office](https://raw.githubusercontent.com/Manohar8142/Manohar8142/main/pixel-agents-profile.gif)
[Watch the full recording](pixel-agents-personal.mp4) · [Pixel Agents](https://pixel-agents.com/)

I design and ship production agentic AI systems. For 2+ years I've worked across travel, fintech and healthcare: multi-agent platforms on **Google ADK, LangChain and LangGraph**, agent-to-agent collaboration over the **A2A protocol**, tool integration through **MCP servers**, real-time **voice agents with ElevenLabs and Twilio**, and **Agentic RAG** pipelines that turn financial documents into answers and charts.

- 🧭 **Now:** AI/ML Engineer (Multi-Agent & Voice AI) at Mondee Inc. (now Tabhi), building an end-to-end AI travel assistant for search, booking, changes and the full trip lifecycle
- 🔊 Real-time telephony agents with streaming TTS and human handoff for high-risk actions
- 🛡️ Agent security: runtime authorization for every tool call ([Tool-gate](https://github.com/Manohar8142/Tool-gate), [OWASP ACS Guardian](https://github.com/Manohar8142/acs-guardian-toolgate))
- 📄 IEEE-published author in deep learning for medical imaging (AIMLA 2024)

---

## 🤖 Talk to my agent

This profile runs a real AI agent. **[Open an issue titled `ask: <your question>`](https://github.com/Manohar8142/Manohar8142/issues/new?title=ask%3A+)** and `manohar.agent` (GitHub Actions + GPT-OSS 120B on Groq) plans, searches my knowledge base and replies in under a minute, with its full trace.

```text
visitor ──issue──▶ GitHub Actions ──▶ manohar.agent ──▶ plan ▸ search_kb() ▸ compose
                                            │
                                            └──▶ comment + close issue + update this README
```

**Recent questions**

<!--ASK:START-->
| # | Question | manohar.agent says |
|---|---|---|
| [#10](https://github.com/Manohar8142/Manohar8142/issues/10) | What has Manohar built with voice AI? | Built voice‑booking‑agent, jarvis‑pa, Tabhi voice agents, and a multilingual clinic receptionist. |
<!--ASK:END-->

## 🧠 Agent log

<!--LOG:START-->
- 🛠️ Create `gpt-researcher` repo and open initial pull request.  
- 🍴 Fork `gpt-researcher` and `claude-certification-zero-to-hero` for experimentation.  
- 📊 Create `spotter-freight-rate-prediction` repo, focusing on agentic AI and voice agents.

<sub>✍️ Written by an agent from my public commits · updated 27 Dec 2026</sub>
<!--LOG:END-->

---

## 🕸️ How I architect agents

```mermaid
flowchart LR
    U([User · phone / chat]) --> V[Voice layer<br/>Twilio · LiveKit · STT/TTS]
    V --> O{Orchestrator<br/>Google ADK · LangGraph}
    O -- A2A --> F[Flight agent]
    O -- A2A --> H[Hotel agent]
    O -- A2A --> R[RAG agent]
    F & H & R --> G[[Tool-gate<br/>allow · deny · ask]]
    G -- MCP --> T[(Tools & APIs)]
    G -. risky action .-> P([Human handoff])
```

---

## 🛠️ Tech stack

**Agentic frameworks**

![Google ADK](https://img.shields.io/badge/Google_ADK-4285F4?style=flat-square&logo=google&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langgraph&logoColor=white)
![A2A Protocol](https://img.shields.io/badge/A2A_Protocol-34A853?style=flat-square)
![MCP](https://img.shields.io/badge/MCP_Servers-000000?style=flat-square&logo=modelcontextprotocol&logoColor=white)
![AGNO](https://img.shields.io/badge/AGNO-FF6F00?style=flat-square)

**Voice & real-time**

![ElevenLabs](https://img.shields.io/badge/ElevenLabs-000000?style=flat-square&logo=elevenlabs&logoColor=white)
![Twilio](https://img.shields.io/badge/Twilio-F22F46?style=flat-square&logo=twilio&logoColor=white)
![WebSockets](https://img.shields.io/badge/WebSockets-010101?style=flat-square&logo=socketdotio&logoColor=white)

**LLMs, RAG & ML**

![RAG](https://img.shields.io/badge/Agentic_RAG-8A2BE2?style=flat-square)
![Hugging Face](https://img.shields.io/badge/Hugging_Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-D00000?style=flat-square&logo=keras&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![OCR](https://img.shields.io/badge/OCR_+_LLM-5C2D91?style=flat-square)

**Backend, data & tools**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=postgresql&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Tableau](https://img.shields.io/badge/Tableau-E97627?style=flat-square&logo=tableau&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=flat-square&logo=powerbi&logoColor=black)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

---

## 🚀 Featured agents

| Agent | Mission | Stack |
|---|---|---|
| 🟢 [**Tool-gate**](https://github.com/Manohar8142/Tool-gate) | Runtime per-action authorization for AI agent tool calls: deny / allow / ask policies with session taint tracking. Works with Claude Code, MCP and any framework. | Python · MCP · policy engine |
| 🟢 [**a2a-mcp-travel-agents**](https://github.com/Manohar8142/a2a-mcp-travel-agents) | An orchestrator discovers flight, hotel and booking agents by their A2A agent cards and delegates; every tool call goes through an MCP server. | A2A · MCP · FastAPI |
| 🟢 [**voice-booking-agent**](https://github.com/Manohar8142/voice-booking-agent) | A phone receptionist you can call: Twilio Media Streams, ElevenLabs streaming TTS, LLM tool calls to book and cancel, human handoff. | FastAPI · Twilio · ElevenLabs |
| 🟢 [**agentic-finance-rag**](https://github.com/Manohar8142/agentic-finance-rag) | LangGraph planner routes questions to hybrid retrieval, an exact calculator and Plotly charts. Numbers come from tools, never the LLM. | LangGraph · FAISS · Streamlit |
| 🟢 [**acs-guardian-toolgate**](https://github.com/Manohar8142/acs-guardian-toolgate) | Guardian for the OWASP Agent Control Standard: signed JSON-RPC, replay rejection, SHA-256 audit chain. | JSON-RPC · HMAC · Tool-gate |
| 🟡 [**jarvis-pa**](https://github.com/Manohar8142/jarvis-pa) | Personal voice assistant: morning brief calls, talk-back reminders, call screening, WhatsApp research. | Pipecat · Deepgram · Groq |

**Also here:** [RAG Academy](https://github.com/Manohar8142/RAG) (10 RAG patterns, [live demo](https://rag-pied-rho.vercel.app)) · [Tasks](https://github.com/Manohar8142/Tasks) (SWE-agent task suite with execution-based reward) · [Freight rate prediction](https://github.com/Manohar8142/spotter-freight-rate-prediction)

---

## 📊 Activity

<div align="center">

<img src="profile-3d-contrib/profile-night-rainbow.svg" alt="3D contribution skyline" width="100%" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Manohar8142/Manohar8142/output/github-snake-dark.svg" />
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/Manohar8142/Manohar8142/output/github-snake.svg" />
</picture>

<img src="https://streak-stats.demolab.com?user=Manohar8142&theme=tokyonight&hide_border=true" alt="GitHub streak" />

</div>

---

## 📄 Publication

**R. Manohar et al.**, *"Leveraging Deep Learning for Early Stage Diabetic Retinopathy Detection: A Novel CNN and Transfer Learning Comparison,"* IEEE AIMLA 2024.
[doi: 10.1109/AIMLA59606.2024.10531542](https://doi.org/10.1109/AIMLA59606.2024.10531542)

A novel CNN for early-stage diabetic retinopathy detection from retinal fundus images, benchmarked against VGG19 and ResNet101 transfer-learning baselines.

---

## 📫 Contact

[![LinkedIn](https://img.shields.io/badge/LinkedIn-rayavarapu--manohar-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rayavarapu-manohar)
[![Email](https://img.shields.io/badge/Email-rayavarapumanohar2002%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:rayavarapumanohar2002@gmail.com)

Open to conversations about multi-agent systems, voice AI and production LLM engineering.
