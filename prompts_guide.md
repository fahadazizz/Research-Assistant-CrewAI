# Context Engineering and Prompting Best Practices for Research Assistant

This guide outlines the context engineering principles and best practices used in the Research Assistant multi-agent system to ensure high-quality, accurate, and hallucination-free research outputs.

## Core Principles

### 1. **Explicit Role Definition**
Each agent has a clearly defined role, goal, and backstory that:
- Sets expertise expectations
- Defines scope of responsibility
- Establishes quality standards
- Creates appropriate mental models

**Example:** The Critique Agent is explicitly positioned as a "peer reviewer" with "rigorous standards" to create the right mindset for quality assurance.

### 2. **Structured Task Decomposition**
Complex research is broken into 6 sequential tasks:
1. Planning - Define what to do
2. Web Search - Gather online sources
3. Paper Search - Gather academic sources
4. Reasoning - Analyze and synthesize
5. Critique - Validate quality
6. Synthesis - Produce final output

**Why:** This prevents cognitive overload and ensures each step receives appropriate attention.

### 3. **Explicit Anti-Hallucination Measures**

#### Citation Requirements
- Every factual claim must cite sources
- Citations use standardized formats: [Author/Source Year] or [URL]
- Agents are instructed to "never make claims without evidence"

#### Source Grounding
- Reasoning Agent: "For EVERY claim you make, reference the specific source(s)"
- Critique Agent: "Check every claim against the source material"

#### Uncertainty Marking
- Distinguish between: facts, debates, and speculation
- "Clearly mark any uncertainties or areas where evidence is limited"

### 4. **Multi-Layer Validation**

The workflow includes redundant validation:
- **Reasoning Agent** is instructed to be evidence-based
- **Critique Agent** explicitly checks for hallucinations
- **Synthesis Agent** works from "validated reasoning"

### 5. **Context Propagation**
Tasks use the `context` field to pass information:
```yaml
reasoning_task:
  context:
    - planning_task
    - web_search_task
    - paper_search_task
```

This ensures agents have full context from prior work.

## Agent-Specific Strategies

### Planning Agent
**Goal:** Create clear, actionable research plans

**Key Prompts:**
- "Create a comprehensive, structured research plan"
- Include "flaw-evaluation criteria" to pre-define what to look for
- Define "success criteria" upfront

**Why:** Clear planning prevents scope creep and ensures systematic coverage.

### Search Agents (Web & Paper)
**Goal:** Retrieve high-quality, relevant sources

**Key Prompts:**
- "Focus on quality over quantity - prioritize authoritative sources"
- "For each source, note title, URL, key points, and date"
- "Aim for a mix of recent and foundational works"

**Why:** Explicit quality criteria prevent irrelevant or low-quality sources.

### Reasoning Agent
**Goal:** Deep, evidence-based analysis

**Key Prompts:**
- "For EVERY claim you make, reference the specific source(s)"
- "Distinguish clearly between: established facts, current debates, speculation"
- "Apply the flaw-evaluation criteria from the planning phase"

**Anti-Hallucination:**
- Explicit instruction to cite every claim
- Requirement to distinguish fact from interpretation
- Instruction to mark uncertainties

### Critique Agent
**Goal:** Quality assurance and hallucination detection

**Key Prompts:**
- "Check for: Citation Quality, Logical Consistency, Completeness, Evidence-Claim Alignment, Hallucination Detection, Gaps, Balance"
- "Be specific - quote problematic statements and explain what's wrong"
- "If issues found, state exactly what needs to change"

**Why:** Creates a "red team" that catches errors before final output.

### Synthesis Agent
**Goal:** Polished, comprehensive final output

**Key Prompts:**
- "Based on validated reasoning and all gathered information"
- "Include all key insights from the reasoning analysis"
- "Incorporate feedback from critique"
- "Provide proper citations for all claims"

**Why:** Ensures final report is grounded in validated work.

## Memory Integration

The system uses CrewAI's memory features:
- **Short-term memory:** Conversation context within a session
- **Long-term memory:** Persistent knowledge across sessions
- **Entity memory:** Tracking key concepts and relationships

**Memory Tool:** Custom `MemoryStorageTool` allows agents to explicitly store/retrieve insights.

**Best Practice:** Store key findings with descriptive keys for easy retrieval.

## Output Formatting Standards

### Citation Format
- Academic papers: `[Authors Year]` - e.g., `[Vaswani et al. 2017]`
- Web sources: `[Source Name]` or `[URL]`
- Always link back to source in References section

### Structured Outputs
All tasks specify expected output structure:
- Clear sections with markdown headers
- Bullet points for lists
- Explicit word counts or result counts where appropriate

**Example:**
```yaml
expected_output: >
  A detailed research plan with:
  - Research Objectives (2-4 questions)
  - Search Strategy (specific queries)
  - ...
```

## Common Pitfalls and Solutions

### Pitfall 1: Vague Instructions
❌ "Research AI topics"
✅ "Search arXiv for papers on chain-of-thought prompting, focusing on papers from the last 2-3 years"

### Pitfall 2: Missing Citation Requirements
❌ "Analyze the findings"
✅ "Analyze the findings, citing specific sources with [Author Year] format for every claim"

### Pitfall 3: No Quality Validation
❌ Single-pass generation
✅ Multi-agent validation (Reasoning → Critique → Synthesis)

### Pitfall 4: Unconstrained Outputs
❌ "Write a report"
✅ "Write a report with these sections: Overview, Key Findings, Analysis, Limitations, Implications, References"

## Evaluation Criteria

To assess research quality, check:
1. **Completeness:** All research questions answered?
2. **Evidence:** Every claim cited?
3. **Accuracy:** Citations match source content?
4. **Balance:** Multiple perspectives considered?
5. **Clarity:** Well-structured and readable?
6. **Limitations:** Gaps and uncertainties acknowledged?

## Example Query Patterns

### High-Quality Query
```
Topic: "Chain-of-Thought prompting techniques and their limitations in large language models"
```
**Why Good:** Specific technique, asks for limitations (critical analysis)

### Medium-Quality Query
```
Topic: "Recent advances in Retrieval Augmented Generation"
```
**Why Medium:** Clear topic, but could be more specific about what aspects to focus on

### Low-Quality Query (Improve First)
```
Topic: "AI"
```
**Why Poor:** Too broad, no focus, unclear what to research

**Improvement:** "Ethical considerations in deploying large language models in production systems"

## Tips for Users

1. **Be Specific:** The more specific your query, the better the research
2. **Ask for Critical Analysis:** Include words like "limitations", "challenges", "flaws"
3. **Define Scope:** Specify time frames (e.g., "since 2023") or domains
4. **Request Comparisons:** "Compare X and Y" yields richer analysis
5. **Iterate:** Use insights from one query to refine follow-up queries

## Maintenance and Improvement

### Monitor These Metrics:
- Citation rate: % of claims with sources
- Source quality: Are sources authoritative?
- Critique pass rate: What % of reasoning passes first time?
- User satisfaction: Does the report answer the question?

### Continuous Improvement:
- Review failed critiques to identify prompt weaknesses
- Update agent backstories based on observed behaviors
- Refine task descriptions when outputs don't meet expectations
- Add new evaluation criteria as patterns emerge

---

**Remember:** Good prompting is about being explicit, specific, and systematic. Every instruction should have a clear purpose aligned with quality and accuracy goals.
