import math

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

numb = int(input("Enter a number: "))

if is_prime(numb):
    print(f"{numb} is a prime number")
else:
    print(f"{numb} is not a prime number")
    

