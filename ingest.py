from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

# Which document folders each user can see
ACCESS = {
    "student": ["student"],
    "faculty": ["student", "faculty"],
    "admin": ["student", "faculty", "admin"],
}

# 1. Read the PDFs, one Document per page
pages = []
for path in Path("data").glob("*/*.pdf"):
    for number, page in enumerate(PdfReader(path).pages, start=1):
        pages.append(Document(
            page_content=page.extract_text(),
            metadata={"role": path.parent.name, "source": path.name, "page": number},
        ))

# 2. Cut pages into small overlapping pieces
splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=20)
chunks = splitter.split_documents(pages)

# 3. Turn the pieces into numbers and save them
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
db = Chroma(collection_name="college", embedding_function=embeddings,
            persist_directory="chroma_db")
db.reset_collection()  # prevents duplicates when you run this again
db.add_documents(chunks)
print("Saved", len(chunks), "chunks")

# 4. Test: same question, different roles
question = "What is the lab equipment budget?"
for user, folders in ACCESS.items():
    results = db.similarity_search(question, k=3, filter={"role": {"$in": folders}})
    print(user, "can see:", [doc.metadata["source"] for doc in results])