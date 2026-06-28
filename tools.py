import random

JOKES = {
    "tech": [
        "Why do programmers prefer dark mode? Because light attracts bugs.",
        "Why did the computer catch a cold? It left its Windows open.",
        "Why do developers hate meetings? Because they are always in a loop.",
        "Why did the developer go broke? Because he used up all his cache.",
        "Why was the computer tired? It had too many tabs open.",
        "Why did the programmer quit his job? He did not get arrays.",
        "Why do coders love coffee? Because it helps them Java.",
        "Why was the JavaScript developer sad? Because he did not null his feelings.",
        "Why did the phone need therapy? It lost its connection.",
        "Why do programmers hate nature? Too many bugs."
    ],
    "school": [
        "Why did the student eat his homework? Because it was a piece of cake.",
        "Why was the math book sad? Because it had too many problems.",
        "Why did the teacher wear sunglasses? Because her students were too bright.",
        "Why did the student bring a ladder to school? Because he wanted to go to high school.",
        "Why did the pencil go to therapy? It could not draw boundaries.",
        "Why was the history book always calm? Because it knew the past.",
        "Why did the student sit on the clock? He wanted to be on time.",
        "Why did the teacher go to the beach? To test the waters.",
        "Why did the student bring string to class? To tie up loose ends.",
        "Why did the student get bad grades? Too many distractions."
    ],
    "dad": [
        "I am reading a book on anti-gravity. It is impossible to put down.",
        "Why do not eggs tell jokes? They would crack each other up.",
        "I used to play piano by ear, now I use my hands.",
        "Why do not skeletons fight? They do not have the guts.",
        "I only know 25 letters of the alphabet. I do not know y.",
        "Did you hear about the restaurant on the moon? Great food, no atmosphere.",
        "I would tell you a construction joke, but I am still working on it.",
        "Why did the scarecrow become a dad? He was outstanding in his field.",
        "I used to hate facial hair, but then it grew on me.",
        "I am on a seafood diet. I see food and I eat it."
    ],
    "funny": [
        "Why do not skeletons fight each other? They do not have the guts.",
        "What do you call fake spaghetti? An impasta.",
        "Why did the scarecrow win an award? Because he was outstanding in his field.",
        "Why did the chicken join a band? Because it had drumsticks.",
        "Why can your nose not be 12 inches long? Because then it would be a foot.",
        "Why did the banana go to the doctor? It was not peeling well.",
        "Why do not scientists trust atoms? Because they make up everything.",
        "What do you call a bear with no teeth? A gummy bear.",
        "Why did the coffee file a police report? It got mugged.",
        "Why did the math teacher break up? Too many problems."
    ]
}

USED_JOKES = set()
NON_JOKE_REPLY = "Sorry, I can only tell jokes."


def is_joke_request(text):
    if not text:
        return False

    text = text.lower()
    keywords = [
        "joke",
        "funny",
        "laugh",
        "make me laugh",
        "tell me a joke",
        "another joke",
        "jokes",
    ]
    return any(keyword in text for keyword in keywords)


def detect_category(text):
    if not text:
        return "funny"

    text = text.lower()

    if any(word in text for word in ["code", "computer", "program", "python", "java", "bug"]):
        return "tech"

    if any(word in text for word in ["school", "teacher", "exam", "study", "student"]):
        return "school"

    if any(word in text for word in ["dad", "father"]):
        return "dad"

    return "funny"


def get_random_joke(category="funny"):
    jokes = JOKES.get(category, JOKES["funny"])
    available_jokes = [joke for joke in jokes if joke not in USED_JOKES]

    if not available_jokes:
        USED_JOKES.clear()
        available_jokes = jokes

    joke = random.choice(available_jokes)
    USED_JOKES.add(joke)
    return joke


def get_joke(text):
    if not is_joke_request(text):
        return NON_JOKE_REPLY

    return get_random_joke(detect_category(text))
