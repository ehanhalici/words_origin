from database.wikitionary_model import session, Word


class WordRepository:

    @staticmethod
    def get(word_name):
        word = session.query(Word).filter_by(name=word_name).first()
        return word

    @staticmethod
    def add(word_name: str, info: dict):
        new_word = Word(name=word_name, info=info)
        session.add(new_word)
        session.commit()