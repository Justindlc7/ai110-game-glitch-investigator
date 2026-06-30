def get_range_for_difficulty(difficulty):
    difficulty = difficulty.lower()  # normalize capitalization
    if difficulty == "easy":
        return 1, 10
    elif difficulty == "normal":
        return 1, 50
    elif difficulty == "hard":
        return 1, 100
    else:
        return 1, 10  # fallback


def parse_guess(raw: str, low: int = None, high: int = None):
    if raw is None or raw == "":
        return False, None, "Enter a guess."
    try:
        if "." in raw:
            value = int(float(raw))
        else:
            value = int(raw)
    except Exception:
        return False, None, "That is not a number."
    if low is not None and high is not None and not (low <= value <= high):
        return False, None, f"Guess must be between {low} and {high}."
    return True, value, None


def check_guess(guess, secret):
    # Always return a (outcome, message) tuple - app.py unpacks this.
    if guess == secret:
        return "Win", "🎉 Correct!"
    if guess < secret:
        return "Too Low", "Too low, try a higher number."
    return "Too High", "Too high, try a lower number."


def update_score(current_score: int, outcome: str, attempt_number: int):
    if outcome == "Win":
        points = 100 - 10 * (attempt_number + 1)
        if points < 10:
            points = 10
        return current_score + points
    if outcome == "Too High":
        if attempt_number % 2 == 0:
            return current_score + 5
        return current_score - 5
    if outcome == "Too Low":
        return current_score - 5
    return current_score
