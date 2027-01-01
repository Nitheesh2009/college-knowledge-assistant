import asyncio
import os

from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.metrics.collections import Faithfulness

from rag import ACCESS, UNKNOWN, ask, db

client = AsyncOpenAI(
    api_key=os.getenv("GOOGLE_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
judge = Faithfulness(llm=llm_factory("gemini-3.5-flash-lite", client=client))

TESTS = [
    ("student", "What attendance do I need for exams?"),
    ("student", "What time should I be back in the hostel?"),
    ("faculty", "How much can I claim for conference travel?"),
    ("faculty", "How soon should test marks be submitted?"),
    ("admin", "How long are backups kept?"),
]


async def main():
    scores = []
    for role, question in TESTS:
        answer, _ = ask(question, role)
        if answer == UNKNOWN:
            print("NOT ANSWERED:", question)
            continue

        docs = db.similarity_search(
            question, k=3, filter={"role": {"$in": ACCESS[role]}})
        result = await judge.ascore(
            user_input=question,
            response=answer,
            retrieved_contexts=[d.page_content for d in docs],
        )
        scores.append(result.value)
        print(f"{result.value:.2f}  {question}  ->  {answer}")
        await asyncio.sleep(10)  # stay within free limits

    if scores:
        print(f"\nAnswered {len(scores)}/{len(TESTS)}, "
              f"average faithfulness {sum(scores) / len(scores):.2f}")


asyncio.run(main())