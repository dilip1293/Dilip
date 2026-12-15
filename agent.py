"""The agent: find the most relevant pieces of your files, then ask Claude."""
import re
import anthropic
from loader import load_chunks

MODEL = "claude-sonnet-5-5"

SYSTEM_PROMPT = (
    "You answer questions using ONLY the document excerpts provided. "
    "After each answer, name the source file(s) in brackets, like [leave_policy.txt]. "
    "If the answer is not in the excerpts, say: \"I couldn't find that in the documents.\" "
    "Never guess."
)


def words(text: str) -> set:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def find_relevant(question: str, chunks, top_n: int = 4):
    """Simple search: score each chunk by how many question words it contains."""
    q = words(question)
    scored = sorted(chunks, key=lambda c: len(q & words(c[1])), reverse=True)
    return [c for c in scored[:top_n] if q & words(c[1])]


def answer(question: str, chunks, client) -> str:
    hits = find_relevant(question, chunks)
    if not hits:
        return "I couldn't find that in the documents."
    context = "\n\n".join(f"[{name}]\n{text}" for name, text in hits)
    reply = client.messages.create(
        model=MODEL,
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Excerpts:\n{context}\n\nQuestion: {question}"}],
    )
    return reply.content[0].text


def main():
    chunks = load_chunks("docs")
    print(f"Loaded {len(chunks)} pieces from your docs folder. Type 'quit' to exit.\n")
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from your environment
    while True:
        question = input("You: ").strip()
        if question.lower() in {"quit", "exit", ""}:
            break
        print("Agent:", answer(question, chunks, client), "\n")


if __name__ == "__main__":
    main()
