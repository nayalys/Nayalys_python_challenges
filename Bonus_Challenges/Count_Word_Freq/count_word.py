
def count_words():
    result = {}

    with open('info.txt', 'r') as file:
        word = file.read()

        # become the text in lowercase
        word = word.lower()

        # Normalize basic sign
        word = word.replace('.', '')
        word = word.replace(',', '')
        word = word.replace(';', '')
        word = word.replace('?', '')
        word = word.replace('/', '')
        word = word.replace(':', '')

        # Split by word
        words = word.split()
        
        for text in words: # Iterates line-by-line efficiently (recommended over .readlines() for large files)
            # Use .strip() or .rstrip() to remove space between words
            # print(line.strip())
            if text in result:
                result[text] += 1
            else:
                result[text] = 1
        
    return result

solution = count_words()
print(solution)

