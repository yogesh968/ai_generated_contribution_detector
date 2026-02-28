
# AI Contribution Detection System

### Transparency & Behavioral Intelligence for AI-Assisted Development

---

## Overview

AI Contribution Detection System is a repository intelligence tool that analyzes Git activity to estimate the likelihood of AI-assisted contributions.

The system evaluates:

- Commit messages
- Code diffs
- Pull request descriptions
- Comments
- Contributor behavior over time

It generates:

- AI Likelihood Scores
- Style Drift Metrics
- Contributor AI Usage Profiles
- Repository-level Analytics

This project aims to improve transparency, governance, and accountability in AI-assisted software development.

---

# Problem Statement

Modern developers increasingly use AI tools to generate:

- Commit messages
- Pull request descriptions
- Code snippets
- Documentation
- Review comments

However, Git platforms do not provide structured mechanisms to detect or flag AI-generated contributions.

This system introduces:

- AI-text detection for commits
- AI-code pattern detection
- Behavioral style drift analysis
- Repository AI-usage analytics
- Contributor-level transparency

---

# System Architecture

```mermaid
flowchart TD
    A[Git Data Ingestion] --> B[Feature Extraction Engine]
    B --> C[AI Likelihood Detection Model]
    C --> D[Style Drift Analyzer]
    D --> E[Explainability Engine]
    E --> F[Visualization Dashboard]
```

---

# High-Level Component Architecture


```mermaid
flowchart LR
    subgraph Data_Layer
        A1[GitHub REST API]
        A2[Local Git Repository]
    end

    subgraph Processing_Layer
        B1[Commit Text Analyzer]
        B2[Code Structure Analyzer]
        B3[Feature Engineering]
    end

    subgraph Intelligence_Layer
        C1[AI Likelihood Classifier]
        C2[Drift Detection Engine]
        C3[Scoring Engine]
    end

    subgraph Presentation_Layer
        D1[Explainability Module]
        D2[Dashboard UI]
        D3[Contributor Profile View]
    end

    A1 --> B1
    A2 --> B1
    A2 --> B2
    B1 --> B3
    B2 --> B3
    B3 --> C1
    C1 --> C2
    C2 --> C3
    C3 --> D1
    D1 --> D2
    D1 --> D3

```


# Tech Stack

## Backend

- Python
- FastAPI
- GitPython
- GitHub REST API
- scikit-learn
- XGBoost
- spaCy
- AST parsing
- NumPy
- Pandas

## Frontend

- React
- Vite
- Recharts or D3.js
- Framer Motion

## Storage

- MongoDB
- Optional local-only mode

---

# Data Ingestion

## Option 1: GitHub API

### Endpoints Used

- `/repos/{owner}/{repo}/commits`
- `/repos/{owner}/{repo}/pulls`
- `/repos/{owner}/{repo}/issues/comments`

### Authentication

- Personal Access Token

### Data Collected

- Commit message
- Author metadata
- Timestamp
- File diffs
- Pull request descriptions
- Comments

---

## Option 2: Local Repository Analysis

```bash
git clone https://github.com/owner/repo.git
```


# Data Processing & Intelligence Modules

---

## Extract Using GitPython

- Commit history
- File changes
- Diff content
- Contributor metadata

---

# Feature Extraction

## Commit Message Features

- Average sentence length
- Grammar consistency
- Vocabulary richness
- Repetition patterns
- Structural uniformity
- Perplexity score (optional)

### Extracted

- Token count
- POS tag distribution
- Sentence variance
- Readability score
- Embedding vector
- Cosine similarity

---

## Code-Level Features

- Comment density
- Identifier entropy
- Naming consistency
- Function length distribution
- Cyclomatic complexity
- AST frequency patterns

### Heuristics

- Over-documented small functions
- Highly uniform naming
- Absence of TODO comments
- Extremely consistent formatting

---

# AI Likelihood Detection Model

## Heuristic Baseline

AI Likelihood Score ∈ [0,1]

### Weighted Scoring Based On

- Linguistic structure
- Comment density
- Naming entropy
- Style consistency

---

## ML-Based Classifier

### Models

- Logistic Regression
- Random Forest
- XGBoost

### Input

- Feature vectors

### Output

- Probability of AI assistance

---

# Style Drift Analysis

## Baseline Window

Previous 30 commits.

### Metrics

- Average message length
- Embedding centroid
- Comment density
- Naming style
- Code complexity

---

## Current Window

Latest 5 commits.

---

# Drift Detection Flow

```mermaid
flowchart TD
    A[Fetch Contributor Commits] --> B[Split into Baseline and Current Windows]
    B --> C[Compute Feature Distributions]
    C --> D[Embedding Similarity Comparison]
    C --> E[Statistical Divergence Calculation]
    D --> F[Drift Score]
    E --> F
    F --> G{Drift > Threshold?}
    G -- Yes --> H[Flag Behavioral Anomaly]
    G -- No --> I[Normal Variation]
```

---

# Drift Detection Metrics

- Cosine similarity
- KL divergence
- Statistical deviation
- Grammar consistency spikes

---

# Explainability Engine

## Example Output

- High grammar consistency (+0.21)
- Comment density spike (+0.18)
- Sudden stylistic drift (+0.27)
- Uniform sentence structure (+0.16)

---

# Dashboard & Visualization

## Repository Dashboard

- AI Likelihood histogram
- AI usage trend
- Contributor ranking
- Suspicious file heatmap

## Contributor Profile

- Style fingerprint
- Drift timeline
- AI score per commit
- Similarity radar chart

---

# Sequence Flow

```mermaid
sequenceDiagram
    participant User
    participant Backend
    participant Repo
    participant Model
    participant Dashboard

    User->>Backend: Select Repository
    Backend->>Repo: Fetch Commits & Diffs
    Repo-->>Backend: Raw Data
    Backend->>Model: Extract Features
    Model-->>Backend: AI Likelihood + Drift Score
    Backend->>Dashboard: Send Structured Results
    Dashboard-->>User: Visual Analytics Display
```

1. User selects repository
2. Backend fetches commits and diffs
3. Feature extraction is performed
4. AI likelihood and drift scores are computed
5. Results are sent to dashboard
6. Visual analytics are displayed

---

# Folder Structure

```plaintext
ai-contribution-detector/
│
├── backend/
│   ├── ingestion/
│   ├── feature_extraction/
│   ├── models/
│   ├── drift/
│   ├── explainability/
│   └── main.py
│
├── frontend/
│   ├── dashboard/
│   ├── contributor-profile/
│   └── components/
│
├── datasets/
├── notebooks/
├── requirements.txt
└── README.md
```


# Development Phases

## Phase 1 – MVP

- Local repository ingestion
- Commit heuristic scoring
- Basic dashboard
- Contributor AI summary

---

## Phase 2 – Behavioral Modeling

- Drift detection
- Code structure analysis
- ML integration

---

## Phase 3 – Advanced Analytics

- AI trend modeling
- Contributor fingerprinting
- Policy enforcement engine
- Governance reports

---

# Ethical Considerations

- Probabilistic detection
- Avoid reputational harm
- Ensure explainability
- Avoid storing proprietary code

---

# Use Cases

- Academic integrity monitoring
- Enterprise AI governance
- Open-source transparency
- Security posture evaluation
- Behavioral anomaly detection
