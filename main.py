from stats import get_book_text, word_count, char_count, chars_dict_to_sorted_list

def print_report():

# relative file path relative to the file making the reference
def main():
    text = get_book_text("./books/frankenstein.txt")
    character_counts = char_count(text)
    char_count_list = chars_dict_to_sorted_list(character_counts)
    print(word_count(text))
    print(char_count_list)

main()
