def Modify_Article(text: str) -> str:
    words = text.split()
    vowels = ("A", "E", "I", "O", "U", "a", "e", "i", "o", "u")

    i = 0

    while i < len(words)-1:
        if words[i] == "a" and words[i+1].startswith(vowels):
            words[i] = "an"

        elif words[i] == "A" and words[i+1].startswith(vowels):
                    words[i] = "An"

        elif words[i] == "an" and not words[i+1].startswith(vowels):
                    words[i] = "a"

        elif words[i] == "An" and not words[i+1].startswith(vowels):
                    words[i] = "A"


        i+=1


    return " ".join(words)
