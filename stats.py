def get_num_words(book_text):
    return len(book_text.split())

def get_num_chars(book_text):
    char_count = {}
    book_text = book_text.lower()
    for char in book_text:
        if char in char_count:
            char_count[char] +=1
        else:
            char_count[char] = 1
    return char_count

def sort_chars(char_count):
    char_count_desc = dict(sorted(char_count.items(), key=lambda item: item[1], reverse=True))
    return char_count_desc
