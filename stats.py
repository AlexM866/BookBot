# Function definitions

## Read in text as string
def get_book_text(filepath: str) -> str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

## Wordcount
def word_count(words: str) -> str:
    num_words = len(words.split())
    message = f"Found {num_words} total words"
    return message

# Character count
def char_count(words: str) -> dict[str, int]:
    lower_string = words.lower()
    char_dict = {}

    for char in lower_string:
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1

    return char_dict

# Helper function: sort_on() -> chars_dict_to_sorted_list()
def sort_on(char: tuple[str, int]) -> int:
    return char[1]

# Characters sorted list
def chars_dict_to_sorted_list(dictionary: dict[str, int]) -> list[tuple[str, int]]:
    lst = list()
    tup = tuple()

    for key in dictionary:
        if key.isalpha() == True:
            tup = (key, dictionary[key])
            lst.append(tup)
        else:
            pass

    sorted_list = sorted(lst, reverse = True, key = sort_on)

    return sorted_list
