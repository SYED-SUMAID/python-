word = "banana"

seen = []

for i in range(len(word)):
    for j in range(i+1,(len(word))):

        if word[i] == word[j]:

         if word[j] not in seen:
            print(word[j])
            seen.append(word[j])