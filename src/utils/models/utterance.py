from dataclasses import dataclass, field

@dataclass
class Utterance:
    index: int
    speaker: str
    message: str
    timestamp: str = ""
    date: str = ""
    ref: int | None = None
    tokens: list[str] = field(default_factory=list)

    def __repr__(self):
        preview = self.message if len(self.message) <= 60 else self.message[:57] + "..."
        return f"[{self.index}] {self.speaker}: {preview}"
