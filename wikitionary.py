from wiktionaryparser import WiktionaryParser
import json

parser = WiktionaryParser()
word = parser.fetch("befriend")

#TODO ekler için derived terms yani türetilmiş kelimeler desteği ekle

print(f"{json.dumps(word[0], indent=4)}")

#print(word)