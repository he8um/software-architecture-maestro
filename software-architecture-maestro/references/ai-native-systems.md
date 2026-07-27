# AI-Native System Architecture

## Components

Model clients, policy gateway, prompt or instruction management, model gateway, retrieval, embeddings, vector or search storage, tools, agent orchestration, memory, evaluation, human review, fallback, and observability.

## Decision areas

Choose model, hosted versus self-hosted, routing, caching, context construction, RAG, fine-tuning, tool permissions, autonomy, human approval, latency, cost, quality, and data handling.

## Failure modes

Model hallucination, stale retrieval, prompt injection, data leakage, invalid tool arguments, tool failure, unbounded loops, model outage, provider policy change, latency spike, cost explosion, unsafe action, and evaluation blind spots.

## Controls

Require structured outputs where appropriate, tool schemas, least privilege, deterministic guards, task budgets, loop limits, grounding evidence, fallback, human approval for high-impact actions, and continuous evaluation.

## Readiness

Do not declare an AI system production-ready without evaluation datasets, acceptance thresholds, failure taxonomy, observability, fallback, incident handling, and cost controls.
