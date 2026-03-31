def get_num_words(text):
    words = text.split()
    return len(words)

def get_character_dictionary(text):
    text_lower_case = text.lower()
    counter = {char: text_lower_case.count(char) for char in set(text_lower_case)}
    return counter

def sort_dictionary(dictionary):
    alpha = {}
    for key in dictionary.keys():
        if key.isalpha():
            alpha[key] = dictionary[key]

    return dict(sorted(alpha.items(), key=lambda item: item[1], reverse=True))       

