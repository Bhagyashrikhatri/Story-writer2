import random

def generate_story(title):
    characters = [
        "a brave hero", "a clever child", "a magical creature",
        "a curious traveller", "a lonely robot", "a kind-hearted girl"
    ]

    settings = [
        "in a peaceful village", "in a mysterious forest", "on a distant planet",
        "near a sparkling river", "inside an ancient castle", "in a futuristic city"
    ]

    conflicts = [
        "discovered a strange clue", "found a hidden treasure",
        "met an unexpected friend", "faced a dangerous challenge",
        "uncovered a deep secret", "saved someone in trouble"
    ]

    endings = [
        "and learned an important lesson.",
        "and became a legend.",
        "and lived happily ever after.",
        "and made many new friends.",
        "and changed their world forever.",
        "and discovered the true meaning of courage."
    ]

    character = random.choice(characters)
    setting = random.choice(settings)
    conflict = random.choice(conflicts)
    ending = random.choice(endings)

    story = f"\nTITLE: {title}\n\nOnce upon a time, {character} lived {setting}. One day, they {conflict} {ending}"
    return story


# --- Main Program ---
user_title = input("Enter your story title: ")
print(generate_story(user_title))
