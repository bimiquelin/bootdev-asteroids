def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()

def get_num_words(text):
    words = text.split()
    return words

def get_num_letters(text: str) -> dict[str,int]:
    counts = {}
    for c in text:
        lowered = c.lower()
        if lowered in counts:
            counts[lowered] += 1
        else:
            counts[lowered] = 1
    return counts

def sort_on(tp_info: tuple[str,int]) -> int:
    return tp_info[1]

def chars_dict_to_sorted_list(dict_recieved: dict[str, int]) -> list[tuple[str, int]]:
    new_chars = []
    for character in dict_recieved:
        num = dict_recieved[character]
        new_chars.append((character,num))
    return sorted(new_chars, reverse=True, key=sort_on)

def print_report(book_path: str, wordcount:int, sortedletters:list[str,int]) -> str:
    print("============ BOOKBOT ============")
    print(f'Analyzing book found at {book_path}')
    print('----------- Word Count ----------')
    print(f'Found {wordcount} total words')
    print('--------- Character Count -------')
    for tp in sortedletters:
        if tp[0].isalpha():
            value = tp[1]
            print(f'{tp[0]}: {value}')
    print('============= END ===============')
