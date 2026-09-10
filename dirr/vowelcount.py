text = "banana"

def max_accuring_char(text):
    freq = {}
    
    for char in text:
        if char in freq: 
           freq[char] = freq[char] + 1
        else:
            freq[char] = 1 

    max_char = ""
    max_count = 0

    for char in freq:
        if freq[char] > max_count:
            max_count = freq[char]
            max_char = char

    return max_char ,max_count

print(max_accuring_char(text))