word = "banana"

freq = {}

for char in word:
    freq[char] = freq.get(char,0) + 1
#else:
    #freq[char] = 1

max_char = ""
max_count = 0

for k in freq:
    if freq[k] > max_count:
     max_count =  freq[k]
     max_char = k


print(max_count,max_char)