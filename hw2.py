def caesar_cipher_numbers(numbers: list) -> list:
    new = [] 
    
    for num_str in numbers:
        summ =''
        for digit in num_str:
            new_digit = (int(digit) + 3) % 10 
            summ += str(new_digit)  
        new.append(summ)  

    return new


lst=[
    "37412",
    "9999",
    "12345",
    "0000",
    "56789"
]

print(caesar_cipher_numbers(lst))



