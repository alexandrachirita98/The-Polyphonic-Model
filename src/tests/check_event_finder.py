import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import nltk
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)

from utils.handlers.parser import Parser
from utils.handlers.tokenizer import Tokenizer
from utils.handlers.event_finder import EventFinder

def main():
    csv_path = Path(__file__).resolve().parents[2] / "chat_logs" / "human_human" / "conversation_ai_ethics.csv"

    utterances = Parser().parse_from_file(str(csv_path))
    Tokenizer().tokenize(utterances)
    events = EventFinder().find_events(utterances)

    convergences = [e for e in events if e.kind == "convergence"]
    divergences = [e for e in events if e.kind == "divergence"]

    print(f"Total events: {len(events)}")
    print(f"Convergences: {len(convergences)}")
    print(f"Divergences:  {len(divergences)}")
    print()
    for event in events:
        print(event)

if __name__ == "__main__":
    main()
