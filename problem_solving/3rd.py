def logical_calc(array, op):
    current_index = 0
    current_value = array[1]
    if op == "AND":
        for i in array[1:]:

            if current_value == "True" and i == "True":
                current_value = True
            else:
                current_value = False

    elif op == "XOR":
        for i in array[1:]:

            if current_value == "True" and i == "True" or current_value == "False" and i == "False":
                current_value = False
            else:
                current_value = True
    elif op == "OR":
        for i in array[1:]:

            if current_value == "True" or i == "True":
                current_value = True
            else:
                current_value = False
    return current_value
