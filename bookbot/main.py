from stats import get_book_text, get_num_letters, get_num_words, chars_dict_to_sorted_list,print_report
import sys


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    relative_path = sys.argv[1]
    text = get_book_text(relative_path)
    num_words = len(get_num_words(text))
    letters = get_num_letters(text)
    sortedletters = chars_dict_to_sorted_list(letters)

    print_report(relative_path, num_words, sortedletters)

main()
