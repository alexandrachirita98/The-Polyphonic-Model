from dataclasses import dataclass, field

@dataclass
class Edge:
    i: int
    j: int
    shared: set[str] = field(default_factory=set)
    kind: str = "lexical"

    def __repr__(self):
        shared_str = "{" + ", ".join(sorted(self.shared)) + "}" if self.shared else "{}"
        return f"Edge({self.i}->{self.j}, {self.kind}, {shared_str})"
