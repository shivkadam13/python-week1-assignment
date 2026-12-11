"""Five basic string-manipulation challenges."""


def reverse_string(text):
    return text[::-1]


def count_vowels(text):
    return sum(character.lower() in "aeiou" for character in text)


def is_palindrome(text):
    cleaned = "".join(character.lower() for character in text if character.isalnum())
    return cleaned == cleaned[::-1]


def sentence_case(text):
    return text.strip().capitalize()


def word_frequency(text):
    frequencies = {}
    for word in text.lower().split():
        frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies


if __name__ == "__main__":
    sample = "Python internship is a great internship"
    print("Reverse:", reverse_string(sample))
    print("Vowels:", count_vowels(sample))
    print("Palindrome:", is_palindrome("Madam"))
    print("Sentence case:", sentence_case("pYTHON MINI CHALLENGES"))
    print("Word frequency:", word_frequency(sample))
