import random
import string

def generate_code(length: int = 10):
    characters = string.ascii_uppercase + string.digits
    return "".join(random.choice(characters) for _ in range(length))