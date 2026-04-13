Term = (input("Enter what you want the term to be: "))

Definition = (input("Enter what you want the definition to be: "))

class flashcard:
    def __init__(self, Term, Definition):
        self.word = Term
        self.meaning = Definition

    def __str__(self):
        return self.word + " ("+self.meaning+" )"
    
flash = []

print("Welcome to flashcard application")

while (True):
    word = input("Enter the name of the word of the flashcard ")
    meaning = input("Enter the meaning of your flashcard ")

    flash.append(flashcard(word,meaning))
    option = int(input("Press 0 if you want to add a new flashcard, Press 1 if you want to continue"))

    if (option):
        break

print("\nYour flashcards:")
for i in flash:
    print(">", i)