def check_anagram(word1: str, word2: str):
    
    word1 = word1.lower()
    word2 = word2.lower()

    word1 = word1.replace(" ", "")
    word2 = word2.replace(" ", "")


    letters1 = sorted(word1)
    letters2 = sorted(word2)


    if letters1 == letters2:
        return True
    else:
        return False


print(check_anagram(input("soz kiriting: "),input("harflari birhil bolgan soz kiriting: ")))         

