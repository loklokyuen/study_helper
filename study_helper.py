import json
from pathlib import Path
import random

DATA_PATH = Path("flashcards.json")

class Flashcard:
    def __init__(self, question: str, answer: str, tag: str = "general"):
        self.question = question
        self.answer = answer
        self.tag = tag

def load_cards() -> list[Flashcard]:
    if DATA_PATH.exists():
        raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        cards = [Flashcard(**item) for item in raw]
        return cards
    return []

def list_cards(cards: list[Flashcard]):
    if not cards:
        print("No cards yet.")
        return
    for i, card in enumerate(cards, start = 1):
        print(f"{i}. [{card.tag}] Q: {card.question} A: {card.answer}")
    print()

def add_card(card: Flashcard, cards: list[Flashcard]):
    cards.append(card)
    save_card(cards)

def save_card(cards: list[Flashcard]):
    raw = json.dumps([card.__dict__ for card in cards], indent=4)
    with open(DATA_PATH, "w") as f:
        f.write(raw)
    print("Card saved.")

def delete_card(index: int, cards: list[Flashcard]):
    if 1 <= index <= len(cards):
        removed = cards.pop(index - 1)
        save_card(cards)
        print(f"Removed card: {removed.question}")
    else:
        print("Invalid index.")

def quiz_user(cards: list[Flashcard], stats: dict):
    if not cards:
        print("No cards to quiz.")
        return
    card = random.choice(cards)
    print(f"Question: {card.question}")
    answer = input("Your answer: ")
    if answer.strip().lower() == card.answer.strip().lower():
        print("Correct!")
        stats["answers_correct"] += 1
    else:
        print(f"Wrong! The correct answer is: {card.answer}")
    stats["answers_total"] += 1

def show_stats(stats: dict):
    total = stats.get("answers_total", 0)
    if total == 0:
        print("You haven't answered any questions yet.")
        return
    correct = stats.get("answers_correct", 0)
    print(f"You have answered {correct} out of {total} questions correctly.")

def main():
    cards = load_cards()
    stats = {"answers_correct": 0, "answers_total": 0}
    while True:
        print("Python Study Helper")
        print("1) List cards")
        print("2) Add card")
        print("3) Delete card")
        print("4) Quiz me")
        print("5) Show stats")
        print("6) Exit")

        choice = input("Select an option: ")
        if choice == '1':
            print("Listing cards...")
            list_cards(cards)
        elif choice == "2":
            print("Adding a card...")
            question = input("Enter the question: ")
            answer = input("Enter the answer: ")
            tag = input("Enter a tag: ") or "general"
            new_card = Flashcard(question, answer, tag)
            add_card(new_card, cards)
        elif choice == "3":
            print("Deleting a card...")
            list_cards(cards)
            index = int(input("Enter the card number to delete: "))
            delete_card(index, cards)
        elif choice == "4":
            print("Starting quiz...")
            quiz_user(cards, stats)
        elif choice == "5":
            print("Showing stats...")
            show_stats(stats)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

        print() 


main()