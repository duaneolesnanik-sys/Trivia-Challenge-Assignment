import requests, os
from html import unescape

def get_questions():
    """Fetches 5 questions and returns them as a list of dictionaries, returns [ ] if  an error occurs"""
    response = requests.get("https://opentdb.com/api.php?amount=5&type=multiple", timeout=10)
    return response.json()["results"] if response.status_code == 200 else []

def get_answer():
    """Prompts the user for an answer to the multiple choice question, repeats until a valid answer is given"""
    while True:
        user = input("\nEnter your answer(1-4): ")
        if user.strip() in ["1","2","3","4"]:
            return int(user)

def ask_question(num, quest_dict):
    """Displays a question, asks for an answer, and returns 0 or 1, based on whether or not the user is correct"""
    print(f"Question {num} of 5\nCategory: {unescape(quest_dict["category"])}\nDifficulty: {quest_dict["difficulty"]}\n\n{unescape(quest_dict["question"])}")
    for ind, answer in enumerate({quest_dict["correct_answer"], *quest_dict["incorrect_answers"]}):
        print(f"{ind+1}. {unescape(answer)}")
        if answer == quest_dict["correct_answer"]:
            correct_num = ind +1
    if get_answer() == correct_num:
        print("Correct")
        return 1
    else:
        print(f"Incorrect\nThe correct answer was: {quest_dict["correct_answer"]}")
        return 0

def main():
    """The main program for trivia"""
    os.system('cls' if os.name == 'nt' else 'clear')
    input("="*40+"\n"+" "*12+"TRIVIA CHALLENGE\n"+"="*40+"\n\n\nBegin: ")
    os.system('cls' if os.name == 'nt' else 'clear')
    correct, success = 0, False
    for ind, question in enumerate(get_questions()):
        print("="*40+"\n"+" "*12+"TRIVIA CHALLENGE\n"+"="*40)
        correct, success = correct+ask_question(ind+1, question), True
        input(f"Current Score: {correct}/{ind+1}\n\n\n\nContinue: ")
        os.system('cls' if os.name == 'nt' else 'clear')
    print("Something went wrong, please try again" if not success else ("="*40+"\n"+" "*14+"FINAL RESULTS\n"+"="*40+f"\nTotal Questions: 5\nCorrect Answers: {correct}\nIncorrect Answers: {5-correct}\nPercentage Score: {correct*20}%\n\nThanks for playing!\n"+"="*40))

if __name__ == "__main__":
    main()