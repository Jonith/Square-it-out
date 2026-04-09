
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

squares = []

for i in range(start, end + 1):
    squares.append(i ** 2)


even_squares = []
odd_squares = []

for num in squares:
    if num % 2 == 0:
        even_squares.append(num)
    else:
        odd_squares.append(num)

print("All squares:", squares)
print("Even squares:", even_squares)
print("Odd squares:", odd_squares)