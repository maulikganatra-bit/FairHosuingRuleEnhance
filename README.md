# 🧪 Fair Housing Compliance Checker – Experiment Log

This branch contains experiments for improving **Fair Housing violation detection** in MLS listings.  
The goal is to move from **regex-based detection** → **Agentic AI-based detection** for better accuracy, context understanding, and fewer false positives/negatives.

---

## 📌 Experiment Overview
- **Project Name**: Fair Housing Compliance Detection
- **Branch**: `exp_1`
- **Focus**: LLM + Websearch pipeline with LangChain and OpenAI GPT-4o-mini for fairhousing violation detection
- **Date Started**: (2025-07-05) YYYY-MM-DD
- **Last Updated**: (2025-07-08) YYYY-MM-DD

---

## 📝 Experiment Details

### 🎯 Objective
Can simple websearch on fair housing rules can be enough context to guide LLM to detect violation from description of the field
  
### ⚙️ Setup
- **LLM Model**: GPT-4o-mini
- **Frameworks**: LangChain, FAISS
- **Retrieval**: duckduckgo web search → embeddings → vector DB
- **Evaluation Method**: manual review, accuracy metrics

### 📂 Data
- **Source**: MLS Remarks field data from june,2025 documents & Fair Housing guidelines  
- **Fields Checked**: `Remarks`, `Agent Remarks`  
- **Sample Size**: 159 detected violation cases

### 🚀 Approach
Web search fair housing guidelines → make a comprehensive prompt to judge if description is a violation → Pass prompt to LLM to check the result

---

## 📊 Experiment Results

| Run | Date       | Model       | Retrieval Method            | Accuracy (AI detected violation / Regex detected violation) |
|-----|------------|-------------|-----------------------------|------------------------------------------------------------|
| 01  | 2025-09-05 | GPT-4o-mini | All results from web search | 20%                                                        |
| 02  | 2025-09-05 | GPT-4o      | All results from web search | 20%                                                        |


---

## 🔍 Observations
- Inconsistency is observed in LLMs to understand cases. Similar cases are judged as both violation and non violation  
- Need to use better models for imnproving accuracy 
- need to provide more context about fair housing rules  

---

## 📌 Next Steps 
- [ ] Evaluate Claude vs. GPT models  
- [ ] Enhance the guiding prompt
- [ ] Provide existing words that are used to detect violation as a context
- [ ] Provide more information from beaches client rules book by using RAG

---

## 🔗 Related Experiments

---

## 👤 Author
- **Owner**: Maulik Ganatra  
