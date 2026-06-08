"""Command-line interface for the RAG system.

Usage:
    python cli.py index ./docs_sample     # index a folder of documents
    python cli.py ask "What is X?"        # one-off question
    python cli.py chat                    # interactive chat with memory
"""
import argparse
import sys

sys.path.insert(0, "src")

from rag.pipeline import RagPipeline  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="RAG over your private documents")
    sub = parser.add_subparsers(dest="command", required=True)

    p_index = sub.add_parser("index", help="Index a folder of documents")
    p_index.add_argument("directory")

    p_ask = sub.add_parser("ask", help="Ask a single question")
    p_ask.add_argument("question")

    sub.add_parser("chat", help="Interactive chat session")

    args = parser.parse_args()
    pipeline = RagPipeline()

    if args.command == "index":
        n = pipeline.index(args.directory)
        print(f"Indexed {n} chunks. Collection size: {pipeline.store.count()}")

    elif args.command == "ask":
        answer = pipeline.ask(args.question)
        print(answer.text)
        print("\nSources:")
        for i, s in enumerate(answer.sources, 1):
            print(f"  [{i}] {s.source} (score {s.score:.2f})")

    elif args.command == "chat":
        history: list[dict] = []
        print("Chat started. Type 'exit' to quit.")
        while True:
            question = input("\nYou: ").strip()
            if question.lower() in {"exit", "quit", "salir"}:
                break
            answer = pipeline.ask(question, history=history)
            print(f"\nAssistant: {answer.text}")
            history.append({"role": "user", "content": question})
            history.append({"role": "assistant", "content": answer.text})


if __name__ == "__main__":
    main()
