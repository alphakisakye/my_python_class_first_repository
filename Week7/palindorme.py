def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]

def collect_palindromes():
    palindromes = []
    print("Enter words. The tool will save the first 5 palindromes you enter.")
    while len(palindromes) < 5:
        user_word = input("Enter a word: ").strip()
        if is_palindrome(user_word):
            print(f"'{user_word}' is a palindrome! Saved.")
            palindromes.append(user_word)
        else:

            print(f"'{user_word}' is not a palindrome. Try another word.")
    print("First 5 palindromes entered:", palindromes)

collect_palindromes()