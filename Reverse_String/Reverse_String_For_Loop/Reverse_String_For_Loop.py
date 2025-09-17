
def Reversed_String(a: str) -> str:
    reversed = ''
    for char in a:
        reversed = char + reversed
    return reversed
print(Reversed_String(input("Enter a string to reverse: ")))