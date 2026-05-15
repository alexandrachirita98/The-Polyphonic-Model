import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import nltk
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)

from utils.handlers.parser import Parser
from utils.handlers.tokenizer import Tokenizer
from utils.handlers.linker import Linker

def main():
    csv_path = Path(__file__).resolve().parents[2] / "chat_logs" / "human_human" / "conversation_ai_ethics.csv"

    utterances = Parser().parse_from_file(str(csv_path))
    Tokenizer().tokenize(utterances)
    edges = Linker().build_edges(utterances)

    print(f"Total edges: {len(edges)}")

    print("\nTop 5 edges by shared word count:")
    top = sorted(edges, key=lambda e: len(e.shared), reverse=True)[:5]
    for edge in top:
        print(f"  {edge}")

    print("\nFirst 5 adjacent edges:")
    adjacent = [e for e in edges if e.kind in ("adjacent", "both")][:5]
    for edge in adjacent:
        print(f"  {edge}")

if __name__ == "__main__":
    main()
