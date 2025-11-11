from inflex import Noun, Verb, Adjective
from inflex.term import Term


def get_converting(words: str) -> dict:
    noun = Noun(words)
    if noun.is_noun():
        noun = Noun(words)
        return {
            "type": "noun",
            "plural": noun.plural(),
            "singular": noun.singular()
        }
    verb = Verb(words)

    if verb.is_verb():
        return {
            "type": "verb",
            "plural": verb.plural(),
            "singular": verb.singular(),
            "past": verb.past(),
            "pres_part": verb.pres_part(),
            "past_part": verb.past_part()
        }
    adj = Adjective(words)

    if adj.is_adj():
        return {
            "type": "adj",
            "plural": adj.plural(),
            "singular": adj.singular(),
            "comparative": adj.comparative(),
            "superlative": adj.superlative(),
        }
    return {}