# Task List

## Task 1
Description: Project Foundation Setup. Create folder structure `/agents`, `/mock_apis`, `/dashboard`, `/audit`, `/state`, `/tests` and initialize `pyproject.toml` with dependencies (langgraph, langchain-openai, fastapi, uvicorn, streamlit, redis). Create `CLAUDE.md`.
Expected Output: Initialized project directory with all empty folders and a valid `pyproject.toml` configuration.
Validation Method: Run `pip install .` or `pip install -r requirements.txt` successfully and verify all folders exist.

## Task 2
Description: Implement State Schema & ADR Logger. Create a LangGraph `TypedDict` for `OnboardingState` and an ADR logger utility to record decisions as append-only JSON.
Expected Output: Python module (`state.py`) containing the complete `OnboardingState` TypedDict and a working `logger.py` for ADRs.
Validation Method: Write a quick test script to instantiate the state and log a dummy ADR entry. Verify the JSON file is created and append-only.

## Task 3
Description: Build FastAPI Mock Servers - Part 1 (JIRA). Create a `/create-account` endpoint that returns 503 or 200 based on a `/toggle-failure` endpoint.
Expected Output: Running FastAPI server exposing JIRA endpoints with failure injection logic.
Validation Method: `curl` the endpoint to confirm it returns 200, then hit `/toggle-failure` and verify it now returns a 503 error.

## Task 4
Description: Build FastAPI Mock Servers - Part 2 (Slack, GWS, HRMS). Implement `/create-channel`, `/invite-user`, `/create-user`, `/employees`, and `/employee/{id}` endpoints.
Expected Output: FastAPI server with endpoints returning realistic JSON responses matching enterprise systems.
Validation Method: Ping all 5 endpoints via HTTP GET/POST and verify proper JSON shapes and 200 status codes.

## Task 5
Description: Implement Orchestrator Agent. Build a LangGraph node that receives `OnboardingState`, decomposes tasks, and manages dependencies.
Expected Output: Orchestrator agent Python script that takes in an `OnboardingState` and outputs the updated state with the expected `task_graph`.
Validation Method: Unit test passing a blank `OnboardingState` and verifying the resulting `task_graph` contains the necessary sequential/parallel steps.

## Task 6
Description: Implement IT Provisioning Agent. Build a LangGraph node for Slack/GWS/JIRA account creation with 3x retry logic and escalation paths on failure.
Expected Output: IT Agent script completing API calls and logging ADRs for each account creation, handling the simulated 503 error correctly.
Validation Method: In a test runtime, trigger the mock JIRA failure and verify the agent retries 3 times before escalating, capturing all logic in ADR.

## Task 7
Description: Implement HR Operations Agent. Build a LangGraph node that assigns a buddy based on the mock HR API directory and compiles a welcome pack.
Expected Output: HR agent script outputting an assigned buddy ID and welcome pack manifest to state, with appropriate ADRs.
Validation Method: Unit test where HR API returns a list of employees; verify the selected buddy meets filter criteria.

## Task 8
Description: Implement Scheduling & Verification Agents. Build the calendar conflict resolver node and the LLM-as-judge compliance verifier node.
Expected Output: Two agent scripts. Scheduling handles conflicts; Verification reviews outputs against an onboarding checklist.
Validation Method: Provide a conflicted calendar scenario and assert alternate proposals; provide a flawed state to Verification and ensure it flags an error.

## Task 9
Description: Implement Diagnostic & Healing Agent. Build the node that inspects execution trace, identifies failures, and handles human escalation strategy.
Expected Output: Diagnostics agent script that triggers after IT Provisioning hard fails.
Validation Method: Mock a system failure and verify the agent's logic routes properly to human escalation rather than crashing the system.

## Task 10
Description: Wire the LangGraph (Full Assembly). Compile the StateGraph combining Orchestrator, Executors, Verifier, and Diagnostic agents with conditional edges for error recovery.
Expected Output: A fully functional compiled LangGraph application.
Validation Method: Pass a dummy 'new_hire' event through the compiled graph from `START` to `END` and verify the final state holds all task completions/escalations.

## Task 11
Description: Build Streamlit Dashboard structure. Create the sidebar (employee form) and main layout for the dashboard (task graph visualization, agent log, metrics).
Expected Output: A running Streamlit app matching the Stitch UI design structure.
Validation Method: Run `streamlit run app.py` and verify all visual components render properly in the browser without backend data.

## Task 12
Description: Wire Streamlit Dashboard to State. Connect the real-time Streamlit dashboard outputs to read from the LangGraph execution payload and ADR log.
Expected Output: Streamlit app consuming and streaming state updates (st.status components) live.
Validation Method: Execute a workflow asynchronously; verify the dashboard turns nodes green/red and ADR logs populate simultaneously.

## Task 13
Description: Add Failure Injection & Demo Mode UI. Implement a toggle in the Streamlit sidebar to control the JIRA mock API failure mode for demonstrating recovery.
Expected Output: A functioning toggle that successfully controls the mock API `/toggle-failure` endpoint.
Validation Method: Toggle switch ON, trigger execution, observe visual error, retry stream on dashboard, and final escalation logged.

## Task 14
Description: Implement Scenario 2 (Meeting-to-Action). Add logic to extract action items from a meeting transcript and assign owners via Mock HRMS.
Expected Output: An additional standalone agent workflow or endpoint processing meeting transcripts.
Validation Method: Submit a raw text transcript and verify outputs flag ambiguous items and assign precise 200 HTTP API mocks.

## Task 15
Description: Implement Scenario 3 (SLA Breach). Add logic that monitors a 48hr procurement approval wait and reroutes to an org chart delegate.
Expected Output: Agent script to read procurement state and apply override logic, pushing to ADR.
Validation Method: Test with a 48hr overdue flag set to True, expecting a successful reassignment override in the output.

## Task 16
Description: Dockerize Application. Write `Dockerfile` and `docker-compose.yml` to boot up FastAPI servers, Streamlit Dashboard, and the LangGraph orchestrator container.
Expected Output: Entire system runs gracefully through one command.
Validation Method: Run `docker compose up --build` on a clean environment. Confirm dashboard is accessible on configured ports and API endpoints are alive.
