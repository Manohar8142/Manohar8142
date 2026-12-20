# Knowledge base for manohar.agent (public facts only)

Name: Rayavarapu Manohar. AI/ML Engineer in Hyderabad, India. Open to agentic AI / voice AI roles (Hyderabad, Bangalore or remote) and freelance builds.
Contact: rayavarapumanohar2002@gmail.com · LinkedIn https://www.linkedin.com/in/rayavarapu-manohar/ · GitHub https://github.com/Manohar8142

## Experience
- AI/ML Engineer, Multi-Agent & Voice AI, Mondee Inc. (now Tabhi), remote, Nov 2025 to present. Architected Tabhi, an end-to-end AI travel assistant (search, booking, cancellation, changes, full trip lifecycle) on Google ADK and LangChain with an agent-per-capability design; A2A multi-agent collaboration across B2B and B2C; MCP servers for tool discovery, auth and context; real-time voice agents with ElevenLabs + Twilio for phone booking and support; agent workflows with human handoff for high-risk actions; WebSocket disruption alerts.
- AI/ML Engineer, Kodecopter, Oct 2024 to Oct 2025. Agentic RAG for a finance department with natural-language charts; OCR + LLM pharmacy backend with sub-second responses; LLM + vector DB pipelines; FastAPI + Docker microservices.
- Data Analyst (freelance), TaskRabbit, Apr to Jul 2024. Python, SQL, Tableau.
- AI/ML Intern, YBI Foundation, Dec 2023 to Feb 2024. TensorFlow and PyTorch models.

## Education and research
- B.Tech, Artificial Intelligence and Data Science, KITS Coimbatore, 2020 to 2024, 81%.
- IEEE AIMLA 2024: "Leveraging Deep Learning for Early Stage Diabetic Retinopathy Detection: A Novel CNN and Transfer Learning Comparison". The novel CNN beat VGG19 and ResNet101. https://doi.org/10.1109/AIMLA59606.2024.10531542

## Stack
Agent frameworks: Google ADK, LangGraph, LangChain, AGNO, A2A protocol, MCP servers, tool calling. Voice: LiveKit, Pipecat, Twilio, ElevenLabs, Deepgram, Sarvam, WebSockets. LLMs: Claude, GPT, Gemini, Groq. RAG: FAISS, hybrid retrieval, re-ranking, Graph RAG. ML: PyTorch, TensorFlow, scikit-learn, LightGBM. Backend: Python, FastAPI, Docker, MongoDB, PostgreSQL, SQL.

## Public projects
- Tool-gate: runtime per-action authorization for AI agent tool calls (allow / deny / ask policies, session taint tracking). Works with Claude Code, MCP and any framework. https://github.com/Manohar8142/Tool-gate
- acs-guardian-toolgate: Guardian for the OWASP Agent Control Standard using Tool-gate: signed JSON-RPC 2.0, replay rejection, SHA-256 audit chain. https://github.com/Manohar8142/acs-guardian-toolgate
- a2a-mcp-travel-agents: orchestrator discovers flight, hotel and booking agents via A2A agent cards; every tool call through an MCP server (FastMCP). https://github.com/Manohar8142/a2a-mcp-travel-agents
- voice-booking-agent: AI phone receptionist on Twilio with LLM tool calls and ElevenLabs streaming TTS, human handoff, full mock mode. https://github.com/Manohar8142/voice-booking-agent
- agentic-finance-rag: LangGraph planner routing to hybrid retrieval, an exact calculator and Plotly charts; numbers come from tools, never the LLM. https://github.com/Manohar8142/agentic-finance-rag
- RAG (RAG Academy): 10 RAG patterns from Basic to Graph RAG and CAG with live step tracing. Demo https://rag-pied-rho.vercel.app https://github.com/Manohar8142/RAG
- Tasks: SWE-agent task suite with sandboxed, execution-based reward. https://github.com/Manohar8142/Tasks
- jarvis-pa: personal voice assistant (Twilio Media Streams, Silero VAD, Deepgram, Groq, ElevenLabs via Pipecat). https://github.com/Manohar8142/jarvis-pa
- spotter-freight-rate-prediction: freight rate model, Ridge on log rate-per-mile plus LightGBM residuals. https://github.com/Manohar8142/spotter-freight-rate-prediction
- In progress (private): multilingual voice receptionist for clinics (Telugu, Hindi, English) on LiveKit + Sarvam with Google Calendar booking.
