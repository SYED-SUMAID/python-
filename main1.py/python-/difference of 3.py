numbers = [2, 7, 4, 9, 12, 3]

for i in range(len(numbers)):
    for j in range(i+1,len(numbers)):
        if numbers[i] - numbers[j] == -5:
            print(numbers[i],numbers[j])