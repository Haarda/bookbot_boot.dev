import sys
from stats import get_num_words
from stats import get_character_dictionary
from stats import sort_dictionary

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    text = get_book_text(book_path)
    words = get_num_words(text)
    character_dictionary = get_character_dictionary(text)
    sort = sort_dictionary(character_dictionary)
    print(f"Found {words} total words")
    
    for key, value in sort.items():
        print(f"{key}: {sort[key]}")

def get_book_text(path):
    with open(path) as file:
        return file.read()

main()
