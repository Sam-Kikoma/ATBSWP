import re


def passwordStrength(password: str) -> str:
    if len(password) < 8:
        return "Password should be 8 characters or longer"

    has_lower = re.search(r"[a-z]", password)
    has_upper = re.search(r"[A-Z]", password)

    if not has_lower or not has_upper:
        return "Password should contain both upper and lowercase characters"

    digit_pattern_obj = re.compile(r"[0-9]")
    digit_check = digit_pattern_obj.search(password)
    if not digit_check:
        return "Password should contain at least one digit"

    return "Password is strong enough"


print(passwordStrength("kleo"))
print(passwordStrength("hitchhikersguidetothegalaxy"))
print(passwordStrength("Hitchhikersguidetothegalaxy"))
print(passwordStrength("Hitchhikersguidetothegalaxy1"))
