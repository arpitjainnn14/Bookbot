import sys
from stats import count_words, count_characters, sort_characters
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

book_path = sys.argv[1]

def get_book_text(file_path):
    with open(file_path) as file:
        content = file.read()
        return content

def main():
    book = get_book_text(book_path)

    print(count_words(book))

    char_dict = count_characters(book)

    sorted_chars = sort_characters(char_dict)

    for item in sorted_chars:
        print(f"{item['char']}: {item['num']}")

main()
print(sys.argv)