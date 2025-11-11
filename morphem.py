from morphemes import Morphemes
from dataclasses import dataclass


@dataclass
class Status:
    not_found = "NOT_FOUND"
    found = "FOUND_IN_DATABASE"


@dataclass
class Log:
    reset_color = "\033[0m"

    black = "\033[30m"
    red = "\033[31m"
    green = "\033[32m"
    yellow = "\033[33m"
    blue = "\033[34m"
    purple = "\033[35m"
    cyan = "\033[36m"
    white = "\033[37m"

    bold = "\033[1m"
    underline = "\033[4m"
    invert = "\033[7m"


@dataclass
class MorphemeTypeColor:
    root = f"{Log.red}%s{Log.reset_color}"
    prefix = f"{Log.green}%s{Log.reset_color}"
    bound =  f"{Log.white}%s{Log.reset_color}"


@dataclass
class MorphemeType:
    root = "root"
    prefix = "prefix"
    bound = "bound"

class Morph:
    def __init__(self):
        self.m = Morphemes("./")

    def search(self, word):
        res = self.m.parse(word)
        print(res)
        return res
    def info(self, word):
        res = self.search(word)
        if res["status"] == Status.not_found:
            print(f"{Log.red}{word} not found{Log.reset_color}")
            return
        for element in res["tree"]:
            if "children" in element:
                children = element["children"]
            else:
                children = [element]
            for child in children:
                if child['type'] == MorphemeType.root:
                    print(MorphemeTypeColor.root % child["text"], end=" ")
                elif child['type'] == MorphemeType.prefix:
                    print(MorphemeTypeColor.prefix % child["text"], end=" ")
                elif child['type'] == MorphemeType.bound:
                    print(MorphemeTypeColor.bound % child["text"], end=" ")
                else:
                    print(child["text"], end=" ")




