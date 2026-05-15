import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import nltk
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)

from utils.handlers.parser import Parser
from utils.handlers.tokenizer import Tokenizer
from utils.handlers.voice_finder import VoiceFinder

def main():
    csv_path = Path(__file__).resolve().parents[2] / "chat_logs" / "human_human" / "conversation_ai_ethics.csv"

    utterances = Parser().parse_from_file(str(csv_path))
    Tokenizer().tokenize(utterances)
    voices = VoiceFinder().find_voices(utterances)

    print(f"Total voices: {len(voices)}")
    for voice in voices:
        print(voice)

if __name__ == "__main__":
    main()
