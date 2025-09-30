def count_words(book):
        list_of_words=book.split()
        count=len(list_of_words)
        return f'Found {count} total words'

def count_characters(book):
        count = {}
        for i in book.lower():
            if i in count:
                count[i] += 1   
            else:
                count[i] = 1    

        return count

def sort_characters(char_dict):
    char_list = []  

    for ch, num in char_dict.items():
        if ch.isalpha():  
            char_list.append({"char": ch, "num": num})

    def sort_on(d):
        return d["num"]
    
    char_list.sort(key=sort_on, reverse=True)

    return char_list
