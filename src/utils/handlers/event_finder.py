import re

from utils.models.utterance import Utterance
from utils.models.event import Event

class EventFinder():

    DIVERGENCE = {"but", "however", "nevertheless", "although",
                  "no", "disagree", "don't think", "actually", "though"}
    CONVERGENCE = {"also", "moreover", "therefore", "yes", "agree",
                   "exactly", "right", "true", "agreed", "indeed"}

    def find_events(self, utterances: list[Utterance]) -> list[Event]:
        events = []
        for i in range(1, len(utterances)):
            words = re.findall(r"[a-z']+", utterances[i].message.lower())[:10]
            window = " ".join(words)

            for marker in self.DIVERGENCE:
                if marker in window:
                    events.append(Event(i, i - 1, "divergence", marker))
                    break

            for marker in self.CONVERGENCE:
                if marker in window:
                    events.append(Event(i, i - 1, "convergence", marker))
                    break

        return events
