class Vowel:
    def __init__(self, text):
        self.text = text
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.text):
            ch = self.text[self.index]
            self.index += 1
            if ch.lower() in "aeiou":
                return ch
        raise StopIteration


word  = "Sumanth muthoju"
iterator = Vowel(word)
print("Vowels:", list(iterator))