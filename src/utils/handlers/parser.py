import csv

from utils.models.utterance import Utterance

class Parser():

    def parse_from_file(self, file_path):
        utterances = []
        with open(file_path, 'r', encoding='utf-8', newline='') as file:
            reader = csv.DictReader(file)
            for i, row in enumerate(reader):
                utterances.append(Utterance(
                    index=i,
                    speaker=row['speaker'],
                    message=row['message'],
                    timestamp=row.get('timestamp', ''),
                    date=row.get('date', ''),
                ))
        return utterances
