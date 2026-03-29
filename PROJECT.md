# Project Overview

## Goal
Agentic AI for Autonomous Enterprise Workflows - a multi-agent system that autonomously orchestrates the Employee Onboarding workflow for Track 2 (Flagship Track) of the ET AI Hackathon 2026.

## Tech Stack
- **Frontend**: Streamlit
- **Backend**: Python 3.11+, LangGraph, FastAPI (for mock APIs), OpenAI/Anthropic API
- **Database**: SQLite (or Redis) for state store, JSON (append-only file) for Audit Logging
- **Auth**: RBAC agent permissions (Simulated via Agent logic)

## Core Features
- 7-Step Autonomous Pipeline (Intake, Accounts, Buddy, Orientation, Welcome Pack, Verification, Audit).
- 6 Specialized Agents (Orchestrator, IT Provisioning, HR Ops, Scheduling, Verifier, Diagnostic).
- Hierarchical Orchestrator-Executor model with error recovery.
- FastAPI-powered mock APIs (JIRA, Slack, GWS, HRMS) with programmable failure injection.
- Real-time Streamlit Dashboard with Task Graph, Agent Log, and ADR Viewer.
- Immutable Agent Decision Records (ADRs) logging mechanism.

## Constraints
- **Performance constraints**: Full onboarding sequence must execute in <5 min demo time with 0 human touchpoints on a happy path. 
- **Security rules**: All agent actions must be logged to ADR. Never hardcode API keys. Strict separation of concerns across agents.
- **Requirements**: Maximum 48 hours hackathon timeline. Must have minimum 5 sequential autonomous steps and at least 1 live error-recovery scenario.

## Definition of Done
- A working Docker Compose prototype that runs the full 7-step onboarding, the error recovery scenario (JIRA failure), and displays it on the real-time Streamlit dashboard.
- Live error recovery (retry, strategy switch, escalation) executes successfully within 30 seconds.
- Immutable audit trail (ADR) generated for every single agent decision.
- System Architecture document (1-2 pages) describing agent connections and data flow.
