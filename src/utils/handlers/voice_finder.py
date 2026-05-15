from collections import Counter

from utils.models.utterance import Utterance
from utils.models.voice import Voice

class VoiceFinder():

    def find_voices(self, utterances: list[Utterance]) -> list[Voice]:
        speaker_voices = {}
        for utterance in utterances:
            if utterance.speaker not in speaker_voices:
                speaker_voices[utterance.speaker] = Voice(utterance.speaker, "speaker", set())
            speaker_voices[utterance.speaker].utterance_indices.add(utterance.index)

        doc_freq = Counter()
        for utterance in utterances:
            for stem in set(utterance.tokens):
                doc_freq[stem] += 1

        candidates = [(stem, count) for stem, count in doc_freq.items() if count >= 3]
        candidates.sort(key=lambda x: x[1], reverse=True)
        top = candidates[:2]

        concept_voices = []
        for stem, _ in top:
            indices = {u.index for u in utterances if stem in u.tokens}
            concept_voices.append(Voice(stem, "concept", indices))

        return list(speaker_voices.values()) + concept_voices
