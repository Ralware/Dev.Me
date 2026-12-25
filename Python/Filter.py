characters = ['h', 'e', 'l', 'l', 'o', 'w', 'o', 'r','l','d']

vowels = list(filter(lambda x: x.lower() in "aeiou",characters))

print('The filtered letters are:',vowels)
      