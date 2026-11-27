"""hello.py — primo script del repository, creato da Kimi."""


def greet(name: str) -> str:
    """Restituisce un saluto personalizzato."""
    return f"Ciao {name}, benvenuto su GitHub!"


if __name__ == "__main__":
    print(greet("Vincent"))
