class TextProcessor:
    @staticmethod
    def find_word(text, word):
        return text.count(word)

    @staticmethod
    def replace_word(text, old_word, new_word):
        return text.replace(old_word, new_word)
