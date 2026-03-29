# Architectural & Project Decisions

This file tracks significant architecture, infrastructure, and feature-related decisions made throughout the project lifecycle.

## Initial Setup Decisions
1. **Framework Choice:** Selected `LangGraph` over `CrewAI`. While CrewAI is faster for prototyping, LangGraph offers critical features needed for the hackathon criteria such as explicit state management typed dicts, conditional routing (required for error recovery tracking), checkpointing, and token streaming. 
2. **LLM Assignment:** Claude Opus 4.6 (or similar capable high-context model) designated as the primary orchestration/reasoning engine due to deep code understanding requirements. Gemini 3.1 Pro/Mini designated for routine task parsing, logging, and data generation to reduce costs and avoid rate limits.
3. **Execution Mode:** Multi-process via Docker Compose. The system is split into independent FastAPI Mock Servers and a centralized LangGraph Orchestration/Dashboard service to simulate real-world networking constraints and delays.
4. **Agent Decision Records (ADR):** Will use append-only JSON logging. While a full relational database could map complex events, append-only JSON is immutable, lightweight, heavily aligns with Hackathon time constraints, and securely tracks every node resolution per Hackathon criteria.
