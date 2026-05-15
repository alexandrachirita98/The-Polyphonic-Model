import re
from nltk.stem import PorterStemmer

from utils.models.utterance import Utterance
from utils.models.voice import Voice
from utils.models.event import Event

class HtmlReporter():

    SPEAKER_COLORS = ["#ffe0b2", "#bbdefb", "#c8e6c9", "#f8bbd0"]
    CONCEPT_COLORS = ["#fff59d", "#b2dfdb", "#e1bee7", "#ffccbc"]
    ROW_HEIGHT = 90

    def render(self, csv_path, utterances: list[Utterance], voices: list[Voice], events: list[Event]) -> str:
        speakers = [v for v in voices if v.kind == "speaker"]
        concepts = [v for v in voices if v.kind == "concept"]

        speaker_color = {v.name: self.SPEAKER_COLORS[i % len(self.SPEAKER_COLORS)] for i, v in enumerate(speakers)}
        concept_color = {v.name: self.CONCEPT_COLORS[i % len(self.CONCEPT_COLORS)] for i, v in enumerate(concepts)}

        stemmer = PorterStemmer()
        rows_html = []
        for u in utterances:
            bg = speaker_color.get(u.speaker, "#eeeeee")
            highlighted = self._highlight(u.message, concept_color, stemmer)
            rows_html.append(
                f'<tr style="background:{bg}">'
                f'<td class="idx">[{u.index}]</td>'
                f'<td class="speaker">{self._escape(u.speaker)}</td>'
                f'<td class="msg">{highlighted}</td>'
                f'</tr>'
            )

        height = max(self.ROW_HEIGHT * len(utterances), 200)
        arrows_svg = self._build_arrows(events, height)

        legend_parts = []
        for v in voices:
            color = speaker_color.get(v.name) if v.kind == "speaker" else concept_color.get(v.name)
            legend_parts.append(
                f'<span class="badge" style="background:{color}">{self._escape(v.name)} '
                f'<small>({v.kind}, {len(v.utterance_indices)})</small></span>'
            )
        legend_html = "".join(legend_parts)

        convergences = sum(1 for e in events if e.kind == "convergence")
        divergences = sum(1 for e in events if e.kind == "divergence")

        return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Polyphonic Analysis</title>
<style>
body {{ font-family: -apple-system, sans-serif; margin: 24px; color: #222; }}
h1 {{ margin: 0 0 8px; }}
.meta {{ color: #666; margin-bottom: 12px; }}
.legend {{ margin-bottom: 20px; }}
.badge {{ display: inline-block; padding: 4px 10px; margin: 4px 6px 4px 0; border-radius: 4px; font-size: 13px; }}
.badge small {{ color: #555; }}
.layout {{ display: flex; align-items: flex-start; }}
table {{ border-collapse: collapse; flex: 1; }}
td {{ padding: 10px 12px; vertical-align: middle; border-bottom: 1px solid #ddd; height: {self.ROW_HEIGHT - 20}px; }}
.idx {{ width: 44px; color: #888; font-family: monospace; font-size: 12px; }}
.speaker {{ width: 110px; font-weight: 600; font-size: 13px; }}
.msg {{ max-width: 640px; line-height: 1.4; }}
.concept {{ padding: 1px 4px; border-radius: 3px; font-weight: 500; }}
.svg-col {{ width: 220px; position: sticky; top: 0; }}
.summary {{ margin-top: 16px; color: #555; font-size: 13px; }}
.legend-arrows {{ margin-top: 8px; font-size: 13px; }}
.legend-arrows span {{ margin-right: 16px; }}
.dot {{ display: inline-block; width: 12px; height: 3px; vertical-align: middle; margin-right: 4px; }}
</style>
</head>
<body>
<h1>Polyphonic Analysis</h1>
<div class="meta">File: {self._escape(str(csv_path))} &middot; Utterances: {len(utterances)} &middot; Convergences: {convergences} &middot; Divergences: {divergences}</div>
<div class="legend"><strong>Voices:</strong> {legend_html}</div>
<div class="legend-arrows">
  <span><span class="dot" style="background:#388e3c"></span>convergence</span>
  <span><span class="dot" style="background:#d32f2f"></span>divergence</span>
</div>
<div class="layout">
  <table>{"".join(rows_html)}</table>
  <div class="svg-col">
    <svg width="220" height="{height}" xmlns="http://www.w3.org/2000/svg">
      {arrows_svg}
    </svg>
  </div>
</div>
</body>
</html>
"""

    def _highlight(self, message: str, concept_color: dict, stemmer) -> str:
        parts = []
        pos = 0
        for m in re.finditer(r"[A-Za-z]+", message):
            if m.start() > pos:
                parts.append(self._escape(message[pos:m.start()]))
            word = m.group(0)
            stem = stemmer.stem(word.lower())
            escaped = self._escape(word)
            if stem in concept_color:
                parts.append(f'<span class="concept" style="background:{concept_color[stem]}">{escaped}</span>')
            else:
                parts.append(escaped)
            pos = m.end()
        if pos < len(message):
            parts.append(self._escape(message[pos:]))
        return "".join(parts)

    def _escape(self, s: str) -> str:
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    def _build_arrows(self, events: list[Event], height: int) -> str:
        defs = (
            '<defs>'
            '<marker id="arrow-divergence" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
            '<path d="M0,0 L0,10 L8,5 z" fill="#d32f2f"/></marker>'
            '<marker id="arrow-convergence" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">'
            '<path d="M0,0 L0,10 L8,5 z" fill="#388e3c"/></marker>'
            '</defs>'
        )
        parts = [defs]
        for e in events:
            y1 = self.ROW_HEIGHT * e.j + self.ROW_HEIGHT // 2
            y2 = self.ROW_HEIGHT * e.i + self.ROW_HEIGHT // 2
            color = "#d32f2f" if e.kind == "divergence" else "#388e3c"
            curve_x = 130
            path = f"M 10 {y1} C {curve_x} {y1}, {curve_x} {y2}, 10 {y2}"
            parts.append(
                f'<path d="{path}" stroke="{color}" stroke-width="2" fill="none" '
                f'marker-end="url(#arrow-{e.kind})" opacity="0.75"/>'
            )
            mid_y = (y1 + y2) / 2
            parts.append(
                f'<text x="{curve_x + 6}" y="{mid_y}" fill="{color}" font-size="11" '
                f'dominant-baseline="middle">{self._escape(e.marker)}</text>'
            )
        return "".join(parts)
