def Convert_To_Decimal(text: str) ->str:
    words = text.split()
    i = 0

    while i < len(words):
        if words[i] == "(hex)" and i > 0:
                words[i-1] = str(int(words[i-1], 16))
                words.pop(i)

        elif words[i]=="(bin)" and i > 0:
                    words[i-1] = str(int(words[i-1], 2))
                    words.pop(i)

        else:
               i += 1
    return " ".join(words)



