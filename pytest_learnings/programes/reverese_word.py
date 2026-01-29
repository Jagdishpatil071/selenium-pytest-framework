"""Input: "I am an SDET"
Output: "SDET an am I"""



name = "I am an SDET"
rev = ""


words = name.split()
print("splitted words : ", words)


rev = " ".join(words[::-1])
print("Reverse string is: ", rev)

