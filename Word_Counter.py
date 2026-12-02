
while True:

    print("\n===== WORD COUNTER =====")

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
        shortest_word = min(words, key=len)
    else:
        longest_word = "No words entered"
        shortest_word = "No words entered"

    print("\n===== RESULT =====")
    print("Words:", word_count)
    print("Characters:", characters)
    print("Characters without spaces:", characters_no_spaces)
    print("Spaces:", spaces)
    print("Sentences:", sentences)
    print("Vowels:", vowels)
    print("Consonants:", consonants)
    print("Longest word:", longest_word)
    print("Shortest word:", shortest_word)

    if words:
        print("Length of longest word:", len(longest_word))
        print("Length of shortest word:", len(shortest_word))

    print("\n===== MENU =====")
    print("1. Count text again")
    print("2. Exit")
    

    choice = input("Enter your choice: ")

    if choice == "1":
        continue

    elif choice == "2":
        print("Thank you for using Word Counter!")
        break

    else:
        print("Invalid choice! Please try again.")
