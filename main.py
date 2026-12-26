import sys
from stats import get_book_text, word_count, char_count, chars_dict_to_sorted_list

def print_report(text_path, word_count, char_count_lst):

    print(" BOOKBOT ".center(33, "="))
    print(f"Analyzing book found at {text_path}...")
    print(" Word Count ".center(34, "-"))
    print(word_count)
    print(" Character Count ".center(35, "-"))
    for key, count in char_count_lst:
        if key.isalpha() == True:
            print(f"{key}: {count}")
    print("============= END ===============")

# relative file path relative to the file making the reference
def main():

    # check sys.argv validity
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        file_path = sys.argv[1]
        text = get_book_text(file_path)
        word_count_message = word_count(text)
        character_dict = char_count(text)
        char_count_list = chars_dict_to_sorted_list(character_dict)

        print_report(file_path, word_count_message, char_count_list)

main()
