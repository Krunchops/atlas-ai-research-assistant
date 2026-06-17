# Atlas - Self-Improving AI Research Analyst

Atlas is a multi-agent AI research system that performs deep research, retrieves relevant historical knowledge, critiques its own outputs, incorporates human feedback, and iteratively improves recommendations before generating a final executive report.

Instead of producing a single response like a traditional chatbot, Atlas follows a structured research workflow inspired by modern AI systems such as OpenAI Deep Research and advanced autonomous agent architectures.

---

## Problem Statement

Most AI assistants suffer from several limitations:

* No long-term memory across research sessions
* No mechanism for self-critique
* No evaluation of recommendation quality
* Limited human feedback integration
* No iterative improvement process
* Direct answer generation without verification

Atlas addresses these problems through a complete research pipeline that combines retrieval, reasoning, evaluation, and revision.

---

## Key Features

### Web-Augmented Research

* Real-time research using Tavily Search
* Current information retrieval
* Multi-source context generation

### Long-Term Semantic Memory

* ChromaDB-powered memory storage
* Persistent knowledge accumulation
* Semantic retrieval across research sessions

### Retrieval-Augmented Generation (RAG)

* Context-aware research
* Historical knowledge integration
* Memory-enhanced reasoning

### Cross-Encoder Reranking

* Candidate retrieval from vector database
* Relevance scoring using CrossEncoder
* Higher-quality context selection

### Reflection Layer

Atlas critiques its own research before generating recommendations.

Questions considered:

* What information is missing?
* What weaknesses exist?
* What additional research is required?

### Human-in-the-Loop (HITL)

Users can:

* Approve research
* Request deeper investigation
* Guide future research directions

### Evaluation & Self-Improvement

Atlas evaluates the quality of its own recommendations.

If recommendations are weak:

Recommendation
↓
Evaluation
↓
Revision
↓
Evaluation

This process continues until the quality threshold is reached or the revision limit is exceeded.

### Executive Report Generation

Produces:

* Executive Summary
* Key Findings
* Technology Trends
* Opportunities
* Learning Roadmap
* Project Suggestions
* Confidence Score
* Final Verdict

---

## System Architecture

User Query
↓
Memory Retrieval (ChromaDB)
↓
Cross-Encoder Reranking
↓
Web Search (Tavily)
↓
Research Agent
↓
Memory Storage
↓
Insight Agent
↓
Reflection Agent
↓
Human Review (HITL)
↓
Recommendation Agent
↓
Evaluation Agent
↓
Revision Agent
↓
Report Agent
↓
Final Executive Report

---

## Tech Stack

### AI & LLM

* LangGraph
* LangChain
* Groq
* Llama 3.1 8B

### Memory & Retrieval

* ChromaDB
* Sentence Transformers
* Vector Embeddings
* Semantic Search

### Search

* Tavily Search API

### Agent Orchestration

* LangGraph StateGraph
* Conditional Routing
* Multi-Agent Architecture

### Validation & Schemas

* Pydantic

### Language

* Python

---

## AI Engineering Concepts Implemented

### Agent Systems

* Multi-Agent Workflows
* Task Decomposition
* Agent Collaboration

### Retrieval Systems

* Retrieval-Augmented Generation (RAG)
* Vector Databases
* Embeddings
* Semantic Search
* Cross-Encoder Reranking

### Advanced Agent Patterns

* Reflection
* Human-in-the-Loop (HITL)
* Evaluation
* Self-Improvement Loops
* Conditional Routing

### LLM Engineering

* Structured Outputs
* Tool Calling
* State Management
* Prompt Engineering

---

## What I Learned

Building Atlas helped me understand how modern AI systems are designed beyond simple chatbot applications.

Key learnings:

* Designing complex multi-agent systems using LangGraph
* Implementing retrieval-augmented generation pipelines
* Building semantic memory with vector databases
* Improving retrieval quality through reranking
* Creating Human-in-the-Loop workflows
* Designing evaluation and self-improvement loops
* Working with structured outputs using Pydantic
* Integrating external tools into AI workflows
* Managing state across distributed agent systems

The biggest lesson was realizing that modern AI systems are not just about prompting an LLM. They are about orchestrating memory, retrieval, reasoning, evaluation, feedback, and iterative improvement into a coherent intelligence pipeline.

---

## Future Improvements

* PostgreSQL Integration
* LangSmith Observability
* Model Context Protocol (MCP)
* Streaming Responses
* FastAPI Backend
* Interactive Dashboard
* Multi-User Support
* PDF Report Export
* Research Session History

---

## Example Use Cases

* Technology Research
* AI Industry Analysis
* Competitive Intelligence
* Startup Opportunity Discovery
* Learning Roadmaps
* Career Planning
* Market Research
* Emerging Technology Tracking

---

## Running Locally

```bash
git clone https://github.com/<your-username>/atlas-ai-research-analyst.git

cd atlas-ai-research-analyst

pip install -r requirements.txt
```

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_key
TAVILY_API_KEY=your_tavily_key
```

Run:

```bash
python play.py
```

---

## Author

**Karan Chaudhary**

Built as part of my AI Engineering journey focused on advanced agent systems, retrieval architectures, and production-grade AI workflows.
