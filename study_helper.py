import json
from pathlib import Path
import random

DATA_PATH = Path("flashcards.json")

class Flashcard:
    def __init__(self, question: str, answer: str, tag: str = "general", type: str = "text", options: list[str] | None  = None):
        self.question = question
        self.answer = answer
        self.tag = tag
        self.type = type
        self.options = options or []

def load_cards() -> list[Flashcard]:
    if DATA_PATH.exists():
        raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        cards = [Flashcard(**item) for item in raw]
        return cards
    print("No flashcards found. Make sure you have a flashcards.json file, or add some cards before you start.")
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
    if card.type == "text":
        answer = input("Your answer: ")
        if answer.strip().lower() == card.answer.strip().lower():
            print("Correct!")
            stats["answers_correct"] += 1
        else:
            print(f"Wrong! The correct answer is: {card.answer}")
        stats["answers_total"] += 1
    elif card.type == "mc":
        correct_answer = -1
        for i, option in enumerate(card.options, start=1):
            print(f"{i}. {option}")
            if card.answer == option:
                correct_answer = i
        if correct_answer < 0:
            print("Error in the flashcard answer.")
            return
        answer = input("Select the correct option number: ")
        if int(answer) == correct_answer:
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
        print("5) Quiz me by topic")
        print("6) Show stats")
        print("7) Exit")

        choice = input("Select an option: ")
        if choice == '1':
            list_cards(cards)
        elif choice == "2":
            while True:
                type = input("Enter the type of the question (text/mc): ")
                if type != "text" and type != "mc":
                    print("Please enter 'text' or 'mc'.")
                else:
                    break
            question = input("Enter the question: ")
            answer = input("Enter the answer: ")
            options = []
            if type == "mc":
                while True:
                    option = input("Enter the option (if you've entered all the options, enter 'done!'): ")
                    if option == "done!":
                        if len(option) < 2:
                            print("Please enter at least 2 options.")
                        else:
                            if answer not in options:
                                print("The answer must be one of the options!")
                            else:
                                break
                    else:
                        options.append(option)
            tag = input("Enter a tag (default: general): ") or "general"
            new_card = Flashcard(question, answer, tag, type, options)
            add_card(new_card, cards)
        elif choice == "3":
            list_cards(cards)
            index = int(input("Enter the card number to delete: "))
            delete_card(index, cards)
        elif choice == "4":
            while True:
                quiz_user(cards, stats)
                cont = input("Continue? (y/n): ")
                if cont.lower().startswith('y') is False:
                    break
        elif choice == "5":
            tags = set(card.tag for card in cards)
            print("Available topics:", ", ".join(tags))
            topic = input("Enter a topic to quiz on: ")
            topic_cards = [card for card in cards if card.tag.strip().lower() == topic.strip().lower()]
            if not topic_cards:
                print(f"No cards found for topic '{topic}'.")
            else:
                while True:
                    quiz_user(topic_cards, stats)
                    cont = input("Continue? (y/n): ")
                    if cont.lower().startswith('y') is False:
                        break
        elif choice == "6":
            show_stats(stats)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

        print() 


main()