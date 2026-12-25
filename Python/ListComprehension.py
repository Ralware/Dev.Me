Word = "String"

WithoutVowels = "".join([x for x in Word if x.lower() not in "aeiou"])

print(WithoutVowels)