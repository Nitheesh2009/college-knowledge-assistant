from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

from rag import ACCESS

# (role asking, question, text the correct chunk must contain)
TESTS = [
    ("student", "What attendance do I need for exams?", "75 percent attendance"),
    ("student", "When does the library close?", "8 AM to 8 PM"),
    ("student", "What happens if I return a book late?", "2 rupees per day"),
    ("student", "Where can I report ragging?", "Room 12"),
    ("student", "What time should I be back in the hostel?", "return by 9 PM"),
    ("student", "When can my parents visit me?", "only on Sundays"),
    ("student", "Can I use a kettle or heater in my room?", "Electric heaters"),
    ("student", "When does the internet stop at night?", "midnight to 5 AM"),
    ("faculty", "How soon should test marks be uploaded?", "within 7 days"),
    ("faculty", "How many students does a mentor handle?", "mentors 20 students"),
    ("faculty", "How early should I apply for a day off?", "2 days in advance"),
    ("faculty", "When are lesson plans due?", "before the semester begins"),
    ("faculty", "How much money can I get to attend a conference?", "15,000 rupees"),
    ("faculty", "What is the reward for publishing a paper?", "5,000 rupees"),
    ("faculty", "How much copying is acceptable in a paper?", "below 10 percent"),
    ("faculty", "Who pays for filing a patent?", "Patent filing costs"),
    ("admin", "How much can we spend on lab equipment?", "5 lakh rupees"),
    ("admin", "How many quotes are needed before buying?", "3 vendor quotations"),
    ("admin", "When is the audit?", "audit takes place in April"),
    ("admin", "What is the money set aside for sports?", "1.5 lakh"),
    ("admin", "How long are backups retained?", "kept for 30 days"),
    ("admin", "How often should staff change passwords?", "every 90 days"),
    ("admin", "Where do I complain about network issues?", "Room 204"),
    ("admin", "When are old computers replaced?", "every 5 years"),
]

pages = []
for path in Path("data").glob("*/*.pdf"):
    for number, page in enumerate(PdfReader(path).pages, start=1):
        pages.append(Document(
            page_content=page.extract_text(),
            metadata={"role": path.parent.name, "source": path.name, "page": number},
        ))

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

print("size | chunks | hit@1 | hit@3 |  MRR | chars sent | leaks")
for size in [100, 200, 500]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=size, chunk_overlap=20)
    chunks = splitter.split_documents(pages)
    db = Chroma.from_documents(chunks, embeddings, collection_name=f"test_{size}")

    first = top3 = score = chars = leaks = 0
    for role, question, expected in TESTS:
        docs = db.similarity_search(
            question, k=3, filter={"role": {"$in": ACCESS[role]}})
        chars += sum(len(d.page_content) for d in docs)
        leaks += sum(d.metadata["role"] not in ACCESS[role] for d in docs)
        for rank, doc in enumerate(docs, start=1):
            if expected in " ".join(doc.page_content.split()):
                first += rank == 1
                top3 += 1
                score += 1 / rank
                break

    n = len(TESTS)
    print(f"{size:4} | {len(chunks):6} | {first/n:5.0%} | {top3/n:5.0%} | "
          f"{score/n:.2f} | {chars//n:10} | {leaks}")