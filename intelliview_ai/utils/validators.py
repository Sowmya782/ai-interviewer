def validate_candidate(name: str, role: str) -> tuple[bool, str]:
    if not name or not name.strip():
        return False, "Please enter your full name."
    if not role or not role.strip():
        return False, "Please enter the job role you are applying for."
    if len(name.strip()) < 2:
        return False, "Please enter a valid full name."
    return True, ""


def validate_answer(answer: str) -> tuple[bool, str]:
    if not answer or not answer.strip():
        return False, "Please provide an answer before continuing."
    if len(answer.strip()) < 3:
        return False, "Your answer is too short. Please add a little more detail."
    return True, ""
