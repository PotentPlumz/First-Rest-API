import variables as v

def convert_one_to_nine(number : int):

    output = ''

    while number > 0:
        match number:
            case 9:
                output += 'IX'
                number -= 9
            case number if number >= 5: 
                output += 'V'
                number -= 5
            case 4:
                output += 'IV'
                number -= 4
            case number if number >= 1:
                output += 'I'
                number -= 1
 
    return output

print(convert_one_to_nine(2))
