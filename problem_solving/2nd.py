def neutralise(s1, s2):
    current_index = 0
    clean_string = ""
    
    for i in s1:
        if i == s2[current_index]:
            clean_string = f"{clean_string}{i}"
        else:
            clean_string = f"{clean_string}0"
        current_index += 1
    return clean_string