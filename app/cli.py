"""
Command-Line Interface (CLI) for Insurance Regulatory Compliance Assistant.
Provides single-query, interactive REPL, and corpus re-indexing modes.
"""

import sys
import argparse
import json
from pathlib import Path

# Ensure repo root is in python path
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.pipeline import ComplianceRAGPipeline
from src.core.logging import get_logger

logger = get_logger("cli")


def print_response(resp):
    """Formats and prints the ComplianceResponse object cleanly."""
    print("\n" + "=" * 75)
    print(f"QUESTION: {resp.query}")
    print("=" * 75)

    if resp.is_abstention:
        print("\n[STATUS: ABSTAINED (OUT-OF-SCOPE / INSUFFICIENT CONTEXT)]")
        print(f"Reason: {resp.abstention_reason or 'No supporting regulatory clause found.'}")
        print(f"Answer: {resp.answer}")
    else:
        print(f"\nAPPLICABLE RULE / POLICY:")
        print(f"  {resp.applicable_rule}")

        print(f"\nSYNTHESIZED COMPLIANCE ANSWER:")
        print(f"  {resp.answer}")

        if resp.timeline_or_threshold:
            print(f"\nTIMELINE / THRESHOLD:")
            print(f"  {resp.timeline_or_threshold}")

        if resp.required_action:
            print(f"\nREQUIRED ACTION:")
            print(f"  {resp.required_action}")

        print(f"\nCLAUSE-LEVEL CITATIONS ({len(resp.citations)} found):")
        for idx, c in enumerate(resp.citations, 1):
            print(f"  [{idx}] Document : {c.document_name}")
            print(f"      Section  : {c.section_id} | Clause: {c.clause_id}")
            print(f"      Excerpt  : \"{c.excerpt}\"")

        print(f"\nCONFIDENCE SCORE: {resp.confidence_score:.2f} / 1.00")

    print(f"\nSTATUTORY DISCLAIMER:")
    print(f"  {resp.disclaimer}")
    print("=" * 75 + "\n")


def main():
    parser = argparse.ArgumentParser(description="Insurance Regulatory Compliance RAG Assistant")
    parser.add_argument("--query", "-q", type=str, help="Single compliance question to evaluate")
    parser.add_argument("--ingest", action="store_true", help="Re-index the synthetic insurance corpus")
    parser.add_argument("--interactive", "-i", action="store_true", help="Launch interactive REPL session")
    parser.add_argument("--json", action="store_true", help="Output raw JSON response")

    args = parser.parse_args()

    pipeline = ComplianceRAGPipeline()

    if args.ingest:
        print("[INGESTION] Indexing synthetic corpus into Chroma and BM25...")
        count = pipeline.ingest_and_index()
        print(f"[INGESTION COMPLETE] Successfully indexed {count} clause chunks.")
        return

    if args.query:
        resp = pipeline.ask(args.query)
        if args.json:
            print(resp.model_dump_json(indent=2))
        else:
            print_response(resp)
        return

    if args.interactive:
        print("\n--- Insurance Regulatory Compliance Assistant (Interactive Mode) ---")
        print("Type your question (or 'exit' / 'quit' to end):\n")
        while True:
            try:
                user_q = input("Compliance Query > ").strip()
                if user_q.lower() in ["exit", "quit", "q"]:
                    break
                if not user_q:
                    continue
                resp = pipeline.ask(user_q)
                print_response(resp)
            except (KeyboardInterrupt, EOFError):
                break
        print("\nExiting. Thank you!")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
