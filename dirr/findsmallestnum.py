
def smallest_num(numbers):
    smallest = numbers[0]
    for num in numbers:
        if num < smallest:
            smallest = num
    return smallest        
numbers = input("Enter the numbers :")
numbers = numbers.split()

min_numbers = []

for num in numbers:
    min_numbers.append(int(num))
    
print(smallest_num(numbers))