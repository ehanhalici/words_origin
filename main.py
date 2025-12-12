import sys
import inflex_helper
from database.wikitionary_repository import WordRepository
from wiktionaryparser import WiktionaryParser
from morphem import Morph
from utils.json_utils import json_dumps





def main(searched_word):
    inflex_res = inflex_helper.get_converting(searched_word)
    print("inflex_res: ", inflex_res)
    m = Morph()
    m.info(searched_word)
    print(":")
    res = WordRepository.get(word_name=searched_word)
    if res is not None:
        print(f"{json_dumps(res.info)}")
        return True
    parser = WiktionaryParser()
    word = parser.fetch(searched_word)
    print(f"{json_dumps(word)}")
    WordRepository.add(word_name=searched_word, info=word)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage : python3 main.py searched_word")
        exit(1)
    searched_word = str(sys.argv[1])
    main(searched_word)
