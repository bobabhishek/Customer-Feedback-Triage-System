# Customer Feedback Triage System

## 📋 Overview

This project implements an **intelligent feedback triaging system** that categorizes and prioritizes customer feedback using both **rule-based heuristics** and **LLM-powered intelligence**. The system compares traditional approaches with modern AI techniques to automatically route feedback to appropriate teams based on urgency and type.

### Key Features

- ✅ **Dual-Approach Triage** – Rule-based baseline vs. LLM-powered analysis
- ✅ **Automated Categorization** – Classifies feedback into predefined categories
- ✅ **Priority Assessment** – Determines urgency levels for routing
- ✅ **Action Recommendations** – Suggests next steps for each feedback item
- ✅ **Azure OpenAI Integration** – Leverages advanced LLM capabilities
- ✅ **Comparative Analysis** – Evaluate AI vs. traditional approaches
- ✅ **Results Persistence** – Stores triage decisions for review and analysis
- ✅ **Interactive CLI** – User-friendly command-line interface

---

## 🎯 Project Purpose

The system demonstrates how AI can enhance customer service workflows by:

1. **Automating categorization** – Classify feedback into business categories
2. **Assessing urgency** – Determine priority based on content analysis
3. **Recommending actions** – Suggest appropriate handling procedures
4. **Providing reasoning** – Explain triage decisions for review and learning
5. **Comparing approaches** – Benchmark LLM intelligence against rule-based systems

This project showcases the transition from rule-based systems to AI-powered decision making in enterprise applications.

---

## 📁 Complete File & Folder Structure

### **Root Level Files**

#### `main.py`

**Purpose:** Primary CLI entry point and user interaction handler  
**Responsibility:**

- Accepts customer feedback via command-line input
- Orchestrates triage process for each feedback item
- Displays triage results to user
- Accumulates and saves all results to file
- Manages application lifecycle

**Key Functions:**

- `main()` – Main event loop for feedback collection and triage

**Workflow:**

1. Displays welcome message
2. Continuously prompts for customer feedback
3. For each feedback:
   - Calls rule-based triage system
   - Calls LLM-based triage system
   - Compares both results
   - Displays triage decision to user
4. On exit, saves all results to JSON file

**Usage:**

```bash
python main.py
```

---

#### `.env`

**Purpose:** Environment configuration and Azure credentials  
**Contains:**

- `AZURE_OPENAI_ENDPOINT` – Azure OpenAI service URL
- `AZURE_OPENAI_KEY` – API authentication key
- `AZURE_OPENAI_DEPLOYMENT` – Model deployment name

**Security Note:** Store securely, never commit to version control.

---

#### `requirements.txt`

**Purpose:** Python dependencies specification  
**Contains:** All packages needed for:

- Azure OpenAI SDK
- JSON processing
- Utility libraries
- Environment management

**Installation:**

```bash
pip install -r requirements.txt
```

---

#### `README.md`

**Purpose:** Project documentation  
**Contains:**

- Architecture overview
- File descriptions
- Setup and usage instructions
- Design rationale

---

### **`config/` Folder** – Configuration & Prompts

Centralized settings and LLM prompt engineering.

#### `config/__init__.py`

**Purpose:** Python package initialization

---

#### `config/settings.py`

**Purpose:** Azure OpenAI credentials and configuration loader  
**Responsibility:**

- Loads environment variables from `.env`
- Provides configuration constants
- Manages API authentication credentials
- Validates required settings

**Key Variables:**

- `AZURE_OPENAI_ENDPOINT` – Service endpoint URL
- `AZURE_OPENAI_KEY` – API authentication key
- `AZURE_OPENAI_DEPLOYMENT` – Model deployment name (e.g., "gpt-4", "gpt-35-turbo")
- `AZURE_OPENAI_API_VERSION` – API version (currently "2024-02-15-preview")

**Best Practices:**

- Centralized credential management
- Environment-based configuration
- No hardcoded secrets
- Easy multi-environment support

---

#### `config/prompts.py`

**Purpose:** LLM prompt templates for feedback triage  
**Responsibility:**

- Defines system prompt for triage agent
- Defines user prompt template for feedback input
- Structures LLM expectations for response format
- Ensures consistent output parsing

**Key Constants:**

- `SYSTEM_PROMPT` – Instructs LLM to act as customer feedback triage expert
  - Defines triage categories (Complaint, Feature Request, Praise, Question)
  - Specifies urgency levels (High, Medium, Low)
  - Outlines recommended actions (Escalate, Forward, Respond, Ignore)
  - Requests structured JSON response

- `USER_PROMPT` – Template for formatting customer feedback
  - Accepts `{feedback}` placeholder
  - Provides context for triage task
  - Requests reasoning explanation

**Example Output Format:**

```json
{
  "category": "Complaint",
  "urgency": "High",
  "action": "Escalate",
  "reasoning": "Customer reports critical system failure"
}
```

**Design Benefits:**

- Separates prompt engineering from business logic
- Easy to A/B test different prompt strategies
- Reusable across multiple triage runs
- Single source of truth for LLM instructions

---

### **`llm/` Folder** – LLM-Based Triage

Artificial Intelligence-powered feedback classification.

#### `llm/__init__.py`

**Purpose:** Python package initialization  
**Exports:** LLM triage functions

---

#### `llm/azure_triage.py`

**Purpose:** LLM-powered feedback triage using Azure OpenAI  
**Responsibility:**

- Initializes Azure OpenAI client
- Formats feedback into LLM prompts
- Calls OpenAI API for triage analysis
- Parses structured response from LLM
- Provides reasoning for categorization

**Key Functions:**

- `llm_triage(feedback: str) -> dict` – Main triage function
  - Input: Customer feedback string
  - Calls Azure OpenAI with system and user prompts
  - Receives structured JSON response
  - Returns parsed dictionary with triage decision

**Response Structure:**

```python
{
    "category": "str",      # Complaint | Feature Request | Praise | Question
    "urgency": "str",       # High | Medium | Low
    "action": "str",        # Escalate | Forward | Respond | Ignore
    "reasoning": "str"      # Explanation of decision
}
```

**Process Flow:**

1. Initialize Azure OpenAI client with credentials from `settings.py`
2. Format message array with system and user prompts
3. Call `chat.completions.create()` with temperature=0 for consistency
4. Parse JSON response from LLM
5. Return structured triage result

**Configuration:**

- Temperature: 0 (deterministic output)
- Model: Configured via `AZURE_OPENAI_DEPLOYMENT`
- API Version: 2024-02-15-preview

**Advantages Over Rule-Based:**

- Understands semantic meaning, not just keywords
- Handles nuanced and context-dependent feedback
- Learns from prompt engineering
- Better reasoning explanations
- Handles novel feedback types

---

### **`baseline/` Folder** – Rule-Based Triage

Traditional heuristic-based feedback classification.

#### `baseline/__init__.py`

**Purpose:** Python package initialization  
**Exports:** Rule-based triage functions

---

#### `baseline/rule_based.py`

**Purpose:** Rule-based feedback triage using keyword matching  
**Responsibility:**

- Implements traditional triage logic
- Uses keyword detection for categorization
- Applies predefined rules
- Provides baseline for comparison
- Fast, deterministic classification

**Key Functions:**

- `rule_based_triage(feedback: str) -> dict` – Performs keyword-based triage
  - Input: Customer feedback string
  - Matches keywords to predefined categories
  - Returns triage decision

**Response Structure:**

```python
{
    "category": "str",      # Complaint | Feature Request | Praise | Question
    "urgency": "str",       # High | Medium | Low
    "action": "str",        # Escalate | Forward | Respond | Ignore
    "reasoning": "str"      # Rule that matched
}
```

**Classification Rules:**

| Keywords                           | Category        | Urgency | Action   | Reasoning                 |
| ---------------------------------- | --------------- | ------- | -------- | ------------------------- |
| crash, error, not working, refund  | Complaint       | High    | Escalate | Critical failure detected |
| please add, feature, would be nice | Feature Request | Medium  | Forward  | Feature-related request   |
| thanks, love, great                | Praise          | Low     | Ignore   | Positive feedback         |
| (default)                          | Question        | Low     | Respond  | Default handling          |

**Process:**

1. Convert feedback to lowercase for case-insensitive matching
2. Check complaint keywords first (highest priority)
3. Check feature request keywords
4. Check praise keywords
5. Default to question category

**Advantages:**

- Fast execution (no LLM latency)
- Fully deterministic and predictable
- No API calls required
- Works offline
- Easy to explain logic

**Limitations:**

- Keyword-dependent accuracy
- No semantic understanding
- Hard to extend
- Misses nuanced feedback
- False positives/negatives common

---

### **`utils/` Folder** – Utility Functions

Shared helper functions and data operations.

#### `utils/__init__.py`

**Purpose:** Python package initialization  
**Exports:** Utility functions

---

#### `utils/io.py`

**Purpose:** Input/Output operations and file handling  
**Responsibility:**

- Saves triage results to JSON
- Manages data persistence
- Ensures directory structure
- Handles file encoding

**Key Functions:**

- `save_results(path: str, data: list) -> None` – Persists triage results
  - Input:
    - `path`: File path for JSON output (e.g., "data/results.json")
    - `data`: List of triage result dictionaries
  - Creates directory if needed
  - Writes data as formatted JSON
  - Handles file errors gracefully

**Output Format:**

```json
[
  {
    "feedback": "The app keeps crashing",
    "baseline_output": {
      "category": "Complaint",
      "urgency": "High",
      "action": "Escalate",
      "reasoning": "Critical failure keywords detected"
    },
    "llm_output": {
      "category": "Complaint",
      "urgency": "High",
      "action": "Escalate",
      "reasoning": "Customer reports critical system failure preventing usage"
    }
  },
  ...
]
```

**Directory Structure:**

- Creates `data/` folder if not exists
- Stores results.json with pretty-printed JSON (2-space indent)
- Preserves previous runs (overwrites on each execution)

---

### **`data/` Folder** – Results Storage

#### `results.json`

**Purpose:** Persisted output of triage operations  
**Contains:** Array of feedback records with both baseline and LLM triage results
**Format:** JSON array with objects containing:

- `feedback` – Original customer feedback text
- `baseline_output` – Rule-based triage result
- `llm_output` – LLM-based triage result

**Usage:** Post-processing, analysis, comparison, and audit trail

---

### **`evaluation/` Folder** – Analysis & Benchmarking

#### `evaluation/__init__.py`

**Purpose:** Python package initialization

---

#### `compare.py`

**Purpose:** Comparative analysis between rule-based and LLM approaches  
**Responsibility:**

- Loads results from JSON
- Compares triage decisions
- Calculates agreement metrics
- Identifies differences
- Provides insights on approach effectiveness

**Potential Analyses:**

- Agreement rate between baseline and LLM
- Accuracy comparison (if ground truth available)
- Category distribution
- Urgency level comparison
- Action recommendation alignment
- Performance metrics (speed, cost)

**Usage:**

```bash
python evaluation/compare.py
```

---

## 🏗️ Architecture & Design

### System Components

```
┌──────────────────────────────────────┐
│      User Input (Feedback)           │
│      (main.py - CLI)                 │
└────────────────┬─────────────────────┘
                 │
     ┌───────────┴────────────┐
     │                        │
┌────▼──────────────────┐  ┌─▼─────────────────┐
│  Rule-Based Triage    │  │ LLM-Based Triage  │
│  (baseline/rule_...)  │  │ (llm/azure_...)   │
│                       │  │                   │
│  - Keyword Matching   │  │ - Azure OpenAI    │
│  - Fast              │  │ - Semantic        │
│  - Offline           │  │ - Context-Aware   │
│  - Deterministic     │  │ - Reasoning       │
└────┬──────────────────┘  └─┬─────────────────┘
     │                       │
     └───────────┬───────────┘
                 │
         ┌───────▼──────────────┐
         │  Results Compilation │
         │  (main.py)           │
         └───────┬──────────────┘
                 │
         ┌───────▼──────────────┐
         │  JSON Persistence    │
         │  (utils/io.py)       │
         │  (data/results.json) │
         └──────────────────────┘
```

### Data Flow

```
Customer Feedback
    ↓
┌─────────────────────────────────────┐
│ Both Triage Systems Process          │
├─────────────────────────────────────┤
│ Baseline:                LLM:        │
│ - Keyword matching      - API call  │
│ - Returns instantly     - Reasoning  │
└─────────────────────────────────────┘
    ↓
Result Dictionary
{
  category, urgency, action, reasoning
}
    ↓
Display to User + Store for Analysis
```

---

## 🚀 Quick Start Guide

### Prerequisites

- Python 3.8+
- Azure OpenAI account with API access
- .env file with credentials

### Installation

```bash
# Navigate to project
cd "Customer Feedback Triage System"

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure credentials
# Copy .env.example to .env and add your Azure credentials
```

### Running the System

```bash
python main.py
```

**Interactive Session:**

```
🟢 Customer Feedback Triage System
Type 'exit' to stop

Enter customer feedback: The app keeps crashing when I try to save files

--- TRIAGE RESULT ---
Category : Complaint
Urgency  : High
Action   : Escalate
Reason   : Application fails to perform core functionality, preventing user productivity
---------------------

Enter customer feedback: Would you consider adding dark mode?

--- TRIAGE RESULT ---
Category : Feature Request
Urgency  : Low
Action   : Forward
Reason   : User suggests feature enhancement for better user experience
---------------------

Enter customer feedback: exit
✅ Results saved to data/results.json
👋 Exiting system
```

---

## 📊 Use Cases

### 1. **Customer Support Routing**

Automatically route incoming feedback to appropriate teams:

- **Complaints (High Urgency)** → Support Engineering (Escalate)
- **Feature Requests (Medium)** → Product Team (Forward)
- **Praise (Low Urgency)** → Marketing/Social (Ignore/Archive)
- **Questions (Low)** → Support Chat (Respond)

### 2. **Workload Prioritization**

Help support teams tackle most critical issues first by filtering high-urgency feedback.

### 3. **AI Transition Strategy**

Compare traditional rule-based systems with AI to understand:

- When rule-based systems are sufficient
- Where AI adds value
- Confidence in AI decisions
- Gradual migration paths

### 4. **Training Data Collection**

Accumulate labeled feedback data to train custom models:

- Ground truth annotations
- Model performance validation
- Continuous improvement

### 5. **Process Improvement**

Analyze triage patterns:

- Most common feedback categories
- Urgency distribution
- Action recommendations
- System performance metrics

---

## 🔑 Key Design Decisions

| Decision                          | Reasoning                                                          |
| --------------------------------- | ------------------------------------------------------------------ |
| **Dual-approach**                 | Compare AI vs. traditional, reduce risk of full migration          |
| **Configuration externalization** | Easy credential management, multi-environment support              |
| **Prompt separation**             | Easy A/B testing, prompt versioning, reusability                   |
| **Results persistence**           | Audit trail, post-processing, analysis, training data              |
| **Modular structure**             | Clear separation of concerns, easy testing, extensibility          |
| **JSON output format**            | Machine-readable, integrates with other systems, analysis-friendly |

---

## 🔌 Extension Points

### Add New Triage Category

1. Update `config/prompts.py` – Add category to system prompt
2. Update `baseline/rule_based.py` – Add keyword rules
3. Retrain/update `config/prompts.py` for LLM behavior

### Switch LLM Provider

1. Modify `llm/azure_triage.py` – Change client and API calls
2. Update `config/settings.py` – New provider credentials
3. Test compatibility with prompt format

### Add Custom Triage Logic

1. Create new function in `baseline/` or `llm/`
2. Call from `main.py`
3. Integrate result into results compilation

### Enhance Analysis

1. Expand `evaluation/compare.py`
2. Add new metrics (accuracy, F1 score, confusion matrix)
3. Create visualizations of triage distribution

---

## 📈 Performance Considerations

### Rule-Based System

- **Speed:** <1ms per feedback (keyword matching)
- **Cost:** Zero API calls
- **Reliability:** 100% uptime (local processing)
- **Accuracy:** Limited by keywords

### LLM-Based System

- **Speed:** 500ms - 2s per feedback (API latency)
- **Cost:** ~$0.001-0.01 per call (variable)
- **Reliability:** Depends on Azure availability
- **Accuracy:** Higher semantic understanding

### Optimization Strategies

- Batch API calls for multiple feedbacks
- Cache common feedback patterns
- Implement rate limiting
- Use rule-based as fallback for LLM failures

---

## 🤝 Contributing

Follow established patterns:

- Keep logic modular and testable
- Document configuration changes
- Maintain separation between triage approaches
- Update results analysis when adding new categories
- Test with diverse feedback samples

---

## 📝 License & Notes

This project demonstrates:

- Customer support automation
- AI integration in business processes
- Comparative AI vs. traditional approaches
- Structured feedback processing
- Production-grade categorization systems

Suitable for:

- System design interviews
- Enterprise support automation
- Team collaboration projects
- Educational demonstrations
