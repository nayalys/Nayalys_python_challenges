def palindrome(texto):
    texto = texto.replace(" ", "").lower()
    return texto == texto[::-1]
    
frase = input("Enter any word: ")
if palindrome(frase):
    print(f"{frase}: it is a palindrome word. ")
else:
    print(f"{frase}: it is not a palindrome word. ")