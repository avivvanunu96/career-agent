---
title: Aviv_Vanunu_Career
app_file: app.py
sdk: gradio
sdk_version: 6.34.0
---
# Career Agent for Aviv Vanunu

A chat app that answers questions about my career as my AI Agent, using `linkedin.pdf` and `summary.txt` as context. It records interested visitors' emails and unanswered questions via Pushover notifications.

Required keys in `.env`: `OPENAI_API_KEY`, `PUSHOVER_USER`, `PUSHOVER_TOKEN`.

## Installation Run
"uv sync"

## Run
uv run app.py

## Choose the chat implementation
The OpenAI Agents SDK is selected by default. To try LangChain with the same
OpenAI model, replace `from openai_chat import chat` in `app.py` with
`from langchain_chat import chat`, then restart the app.

## OpenAI tracing
OpenAI Agents SDK runs create traces named `Career chatbot`, visible in the
OpenAI Platform's Traces dashboard. Traces exclude model and tool inputs and
outputs; they still contain operational metadata. Tracing applies only to the
OpenAI Agents implementation.

## ReDeploy
uv run gradio deploy# career-agent
# career-agent
