def valid_people(n: int) -> bool:
    return 1 <= n <= 10

def clean_name(name: str) -> str:
    return " ".join(name.split())[:30]
