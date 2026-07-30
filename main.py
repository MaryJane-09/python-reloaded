from convert import Convert_To_Decimal
from case import Modify_cases
from article import Modify_Article
from punct import Fix_Punctuation
from quote import Fix_Quotes

try:
    with open("input.txt", "r", encoding="utf-8") as infile:
        text = infile.read()
        print("Reading....")

        text = Convert_To_Decimal(text)
        text = Modify_cases(text)
        text = Modify_Article(text)
        text = Fix_Punctuation(text)
        text = Fix_Quotes(text)

    with open("output.txt", "w", encoding="utf-8") as outfile:
        outfile.write(text)
        print("copy sucessful")

except FileNotFoundError:
    print("file does not exist")