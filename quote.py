def Fix_Quotes(text: str)-> str:
    words = text.split("'")

    for i in range(len(words)):
        if i % 2 == 1:
            words[i] = words[i].strip()

    return "'".join(words)

