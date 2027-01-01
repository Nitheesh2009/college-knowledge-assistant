\# College Knowledge Assistant



A document Q\&A app (RAG) where students, faculty and admins get cited answers only from the documents their role can access.



\## Features

\- Answers from PDFs with file and page citations

\- Role-based access control, applied before text reaches the AI

\- Basic guardrails: input limit, blocked phrases, citation check

\- Backup model if the main Gemini model fails

\- Retrieval benchmark and Ragas evaluation



\## Tech

Python 3.12, Streamlit, LangChain, ChromaDB, all-MiniLM-L6-v2, Gemini API, Ragas



\## Run it (Windows PowerShell)

```powershell

py -3.12 -m venv .venv   # or use the full path to python.exe 3.12

.\\.venv\\Scripts\\Activate.ps1

python -m pip install -r requirements.txt

python make\_docs.py

python ingest.py

streamlit run app.py

```



Create a `.env` file first:



```text

GOOGLE\_API\_KEY=your\_key

STUDENT\_PASSWORD=choose\_one

FACULTY\_PASSWORD=choose\_one

ADMIN\_PASSWORD=choose\_one

```



\## Retrieval benchmark (24 questions, sample data)



| Chunk size | hit@1 | hit@3 | MRR | Characters sent | Leaks |

|---|---|---|---|---|---|

| 100 | 96% | 100% | 0.98 | 183 | 0 |

| 200 | 96% | 100% | 0.98 | 454 | 0 |

| 500 | 100% | 100% | 1.00 | 1201 | 0 |



I chose 200. At 500 each file is a single chunk, so the test is too easy.



\## Answer evaluation

Ragas faithfulness: 1.00 average, 5 of 5 questions answered.



\## Limitations

\- Small, fictional documents

\- Shared password per role, not real user accounts

\- The phrase blocklist can be bypassed; the role filter is the main protection

\- PDFs with selectable text only (no scans or Excel)


## Live demo
https://college-knowledge-assistant-rag.streamlit.app (login required)
