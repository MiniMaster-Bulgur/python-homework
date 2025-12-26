def is_palindrome(text):
    text = text.lower()
    text = text.replace(" ", "")
    return text == text[::-1]


print(is_palindrome("А роза упала на лапу Азора"))
print(is_palindrome("на лапу Азора"))

