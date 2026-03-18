def contains_numbers(text):
    return any(char.isdigit() for char in text)

def count_characters(text):
    return len(text)

def count_words(text):
    return len(text.split())