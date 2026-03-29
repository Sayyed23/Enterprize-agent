# Agentic AI for Autonomous Enterprise Workflows

## Goal
Multi-agent system that autonomously orchestrates the Employee Onboarding workflow for Track 2 (Flagship Track) of the ET AI Hackathon 2026. Minimum 5 sequential steps with live error-recovery and an immutable audit trail.

## Tech Stack
- **Frontend:** Streamlit
- **Backend:** Python 3.11+, LangGraph, FastAPI (Mock APIs), OpenAI/Anthropic API 
- **Database:** SQLite/Redis for state store, JSON for append-only audit logs

## Architecture Rules
1. All agent actions MUST be logged to an Agent Decision Record (ADR).
2. Use LangGraph TypedDict for state transitions (`OnboardingState`).
3. Never hardcode API keys (use mock endpoints).
4. No single agent should do multiple disjoint tasks. Use the Hierarchical Orchestrator-Executor model (Orchestrator, IT, HR Ops, Scheduling, Verifier, Diagnostic).
5. All mock APIs should have programmable failure injection for robust testing.

## File Structure Overview
- `/agents`: Local LangGraph node definitions for the 6 specific agents.
- `/mock_apis`: FastAPI servers mocking external integrations (JIRA, Slack, GWS, HRMS).
- `/dashboard`: Streamlit real-time execution dashboard linking to state logs.
- `/audit`: Sink location for the JSON append-only Agent Decision Records.
- `/state`: Logic defining the `TypedDict` and any state-store persistence models.
- `/tests`: Testing configurations and evaluation scenarios.
