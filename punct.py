import re


def Fix_Punctuation(text: str) -> str:
	p1 = re.compile(r"\s+([?.,!:;]+)")
	p2 = re.compile(r"([?.,!:;]+)\s+")

	text = p1.sub(r"\1 ", text)
	text = p2.sub(r"\1 ", text)
	return text