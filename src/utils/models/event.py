from dataclasses import dataclass

@dataclass
class Event:
    i: int
    j: int
    kind: str
    marker: str

    def __repr__(self):
        return f'Event({self.i}->{self.j}, {self.kind}, "{self.marker}")'
