import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import nltk
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)

from utils.handlers.parser import Parser
from utils.handlers.tokenizer import Tokenizer
from utils.handlers.voice_finder import VoiceFinder
from utils.handlers.event_finder import EventFinder
from utils.handlers.html_reporter import HtmlReporter

def analyze(csv_path: Path, utterances, voices, events) -> str:
    convergences = [e for e in events if e.kind == "convergence"]
    divergences = [e for e in events if e.kind == "divergence"]

    lines = []
    lines.append("=== Polyphonic Analysis ===")
    lines.append(f"File: {csv_path}")
    lines.append(f"Utterances: {len(utterances)}")
    lines.append("")

    lines.append(f"--- Voices ({len(voices)}) ---")
    for voice in voices:
        lines.append(repr(voice))
    lines.append("")

    lines.append(f"--- Convergences ({len(convergences)}) ---")
    for event in convergences:
        lines.append(repr(event))
        lines.append(f"  {utterances[event.j]!r}")
        lines.append(f"  {utterances[event.i]!r}")
    lines.append("")

    lines.append(f"--- Divergences ({len(divergences)}) ---")
    for event in divergences:
        lines.append(repr(event))
        lines.append(f"  {utterances[event.j]!r}")
        lines.append(f"  {utterances[event.i]!r}")
    lines.append("")

    return "\n".join(lines)

def main():
    project_root = Path(__file__).resolve().parents[1]
    chat_logs = project_root / "chat_logs"
    outputs = project_root / "outputs"
    outputs.mkdir(exist_ok=True)

    parser = Parser()
    tokenizer = Tokenizer()
    voice_finder = VoiceFinder()
    event_finder = EventFinder()
    html_reporter = HtmlReporter()

    for csv_path in sorted(chat_logs.glob("*/conversation_ai_ethics.csv")):
        utterances = parser.parse_from_file(str(csv_path))
        tokenizer.tokenize(utterances)
        voices = voice_finder.find_voices(utterances)
        events = event_finder.find_events(utterances)

        report = analyze(csv_path.relative_to(project_root), utterances, voices, events)

        base_name = f"{csv_path.parent.name}_{csv_path.stem}"
        out_path = outputs / f"{base_name}.txt"
        out_path.write_text(report, encoding='utf-8')

        html_path = outputs / f"{base_name}.html"
        html_path.write_text(
            html_reporter.render(csv_path.relative_to(project_root), utterances, voices, events),
            encoding='utf-8',
        )

        convergences = sum(1 for e in events if e.kind == "convergence")
        divergences = sum(1 for e in events if e.kind == "divergence")
        print(f"processed: {out_path.relative_to(project_root)} ({len(voices)} voices, {convergences} convergences, {divergences} divergences)")

if __name__ == "__main__":
    main()
