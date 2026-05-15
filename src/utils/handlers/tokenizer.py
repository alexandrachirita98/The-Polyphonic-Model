from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

from utils.models.utterance import Utterance

class Tokenizer():

    def tokenize(self, utterances: list[Utterance]) -> None:
        stops = set(stopwords.words('english'))
        stemmer = PorterStemmer()
        for utterance in utterances:
            tokens = word_tokenize(utterance.message.lower())
            tokens = [t for t in tokens if t.isalpha()]
            tokens = [t for t in tokens if t not in stops]
            tokens = [t for t in tokens if len(t) >= 3]
            tokens = [stemmer.stem(t) for t in tokens]
            utterance.tokens = tokens
