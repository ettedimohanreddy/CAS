s="Hello World this is python"
def reversed_words(s):
    words=s.split()
    reversed_w=' '.join(reversed(words))
    return reversed_w
print(reversed_words(s))