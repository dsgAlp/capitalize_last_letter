



def capitalize_last_letter(text):
    if text:  # boş string kontrolü
        return text[:-1] + text[-1].upper()
    return text

print(capitalize_last_letter("python"))
