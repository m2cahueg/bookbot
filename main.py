import sys

from stats import (
    get_num_words,
    get_num_chars,
    sort_chars
)

def check_sys():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        return sys.argv[1]


def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()        
    return file_contents

def print_report(file_path,num_words,sorted_chars):
    print("============ BOOKBOT ============")
    print("Analyzing book found at",file_path,"...")
    print("----------- Word Count ----------")
    print("Found", num_words ,"total words")
    print("--------- Character Count -------")
    for entry in sorted_chars:
        if entry.isalpha():
            print(f"{entry.strip()}: {sorted_chars[entry]}")
        else: 
            continue
    print("============= END ===============")
    return

def main():
    file_path = check_sys()
    book_text = get_book_text(file_path)
    num_words = get_num_words(book_text)
    num_chars = get_num_chars(book_text)
    sorted_chars = sort_chars(num_chars)
    print_report(file_path,num_words,sorted_chars)
    
main()