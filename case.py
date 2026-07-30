def Modify_cases(text: str) ->str:
    words=text.split()

    for i in range(len(words) - 1, -1, -1):

        if words[i].startswith("(up,") and words[i].endswith(")"):
            try:
                parts = words[i].split(",")
                num = parts[1].strip(")")
                n = int(num)
            except ValueError:
                continue
            for j in range(1, n+1):
                if i-j >= 0:
                    words[i-j] = words[i-j].upper()
            words.pop(i)
            continue

        if words[i].startswith("(low,") and words[i].endswith(")"):
                    try:
                        parts = words[i].split(",")
                        num = parts[1].strip(")")
                        n = int(num)
                    except ValueError:
                        continue
                    for j in range(1, n+1):
                        if i-j >= 0:
                            words[i-j] = words[i-j].lower()
                    words.pop(i)
                    continue

        if words[i].startswith("(cap,") and words[i].endswith(")"):
                    try:
                        parts = words[i].split(",")
                        num = parts[1].strip(")").strip()
                        n = int(num)
                    except ValueError:
                        continue
                    for j in range(1, n+1):
                        if i-j >= 0:
                            words[i-j] = words[i-j].title()
                    words.pop(i)
                    continue

        if i > 0 and words[i]=="(up)":
            words[i-1] = words[i-1].upper()
            words.pop(i)

        if i > 0 and words[i]=="(low)":
            words[i-1] = words[i-1].lower()
            words.pop(i)

        if i > 0 and words[i]=="(cap)":
            words[i-1] = words[i-1].title()
            words.pop(i)

    return " ".join(words)


print(Modify_cases("i am here (up,3)"))
print(Modify_cases("i am here (cap,3)"))
print(Modify_cases("I AM HERE (low,3)"))
         
         

