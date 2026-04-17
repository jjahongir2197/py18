def is_palindrome(text):

    text = text.lower()

    reversed_text = text[::-1]

    if text == reversed_text:
        return True
    return False


word = input("Enter word: ")

if is_palindrome(word):
    print("Palindrome")
else:
    print("Not palindrome")
