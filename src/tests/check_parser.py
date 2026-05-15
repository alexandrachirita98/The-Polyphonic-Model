import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from utils.handlers.parser import Parser

def main():
    root = Path(__file__).resolve().parents[2] / "chat_logs"
    parser = Parser()
    for csv_path in sorted(root.glob("*/*.csv")):
        utterances = parser.parse_from_file(str(csv_path))
        print(csv_path)
        print(f"Utterances: {len(utterances)}")
        print(f"First: {utterances[0]}")
        print(f"Last:  {utterances[-1]}")
        print()

if __name__ == "__main__":
    main()
