# Write your solution here

story = ""
current = ""

while True:
    word = input("Please type in a word: ")
    if word == "end" or current == word:
        break
    story += word + " "
    current = word
print(story)