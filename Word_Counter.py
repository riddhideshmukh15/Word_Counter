
print("===== WORD COUNTER =====")

text = input("Enter your text: ")

words = text.split()

word_count = len(words)
characters = len(text)
characters_no_spaces = len(text.replace(" ", ""))
spaces = text.count(" ")

sentences = (
    text.count(".")
    + text.count("!")
    + text.count("?")
)

vowels = 0
consonants = 0

for char in text.lower():
    if char in "aeiou":
        vowels += 1
    elif char.isalpha():
        consonants += 1
if words:
    longest_word = max(words, key=len)
else:
    longest_word = "No words entered"
if words:
    shortest_word=min(words,key=len)
else:
    shortest_word="no words entered"

print("\n===== RESULT =====")
print("Words:", word_count)
print("Characters:", characters)
print("Characters without spaces:", characters_no_spaces)
print("Spaces:", spaces)
print("Sentences:", sentences)
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Longest word:", longest_word)
print("shortest word:",shortest_word)

if words:
    print("Length of longest word:", len(longest_word))
