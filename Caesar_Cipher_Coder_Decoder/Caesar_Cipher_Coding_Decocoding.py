def Caesar_Cipher(text, shift):
    """
    Encrypts or decrypts a text using Caesar Cipher with the given shift.
    
    :param text: The input text to be encrypted or decrypted.
    :param shift: The number of positions each letter in the text is shifted.
    :return: The encrypted or decrypted text.
    """
    result = []
    
    for char in text:
        if char.isalpha():
            # Determine if the character is uppercase or lowercase
            base = ord('A') if char.isupper() else ord('a')
            # Shift the character and wrap around using modulo
            shifted_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(shifted_char)
        else:
            # Non-alphabetic characters are added unchanged
            result.append(char)
    
    return ''.join(result)

def Caesar_Decipher(text, shift):
    """
    Decrypts a text using Caesar Cipher with the given shift.
    
    :param text: The input text to be decrypted.
    :param shift: The number of positions each letter in the text is shifted (negative for decryption).
    :return: The decrypted text.
    """
    return Caesar_Cipher(text, -shift)

text = input("Enter the text to encrypt or decrypt: ")
shift = int(input("Enter the shift value (positive for encryption, negative for decryption): "))
if shift < 0:
    print("Decrypted text:", Caesar_Decipher(text, -shift))
else:
    print("Encrypted text:", Caesar_Cipher(text, shift))

while True:
    answer = input("¿Do you want to continue? (Y/N): ").strip().upper()
    if answer == 'Y':
        print("Continue...")
        text = input("Enter the text to encrypt or decrypt: ")
        shift = int(input("Enter the shift value (positive for encryption, negative for decryption): "))
        if shift < 0:
            print("Decrypted text:", Caesar_Decipher(text, -shift))
        else:
            print("Encrypted text:", Caesar_Cipher(text, shift))
        
    elif answer == 'N':
        print("Thanks and Good Bye...")
        break
    else:
        print("Invalid enter, please enter 'Y' o 'N'.")