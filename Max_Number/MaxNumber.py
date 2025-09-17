
def find_max(numbers):
    if not numbers:  # Handle empty list (optional)
        return None  # Or raise an error like: raise ValueError("Empty list provided")
    
    max_num = numbers[0]  # Initialize with the first number
    
    for num in numbers:
        if num > max_num:
            max_num = num  # Update max_num if a larger number is found
    
    return max_num

entrada = input("Introduce varios numeros separados por espacios: ")

try:
    numeros = [float(num) if '.' in num else int(num) for num in entrada.split()]
except ValueError:
    print("¡Error! Introducir solo números.")
    exit()

# Paso 3: Llamar a la función y mostrar el resultado
maximo = find_max(numeros)

if maximo is not None:
    print(f"De la siguiente relación de números: {numeros}, el máximo es: {maximo}")
else:
    print("No se introdujeron números válidos.")