from dataclasses import dataclass, field

@dataclass
class Voice:
    name: str
    kind: str
    utterance_indices: set[int] = field(default_factory=set)

    def __repr__(self):
        return f"Voice({self.name}, {self.kind}, {len(self.utterance_indices)} utterances)"
