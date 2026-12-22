# Excerpt from the Word export. It does not run on its own.

def assign_questions(role) -> list:
    """Deal the questions of each type out to the candidates in turn"""
    by_type = {code: [q for q in role.questions if q.type == code] for code in QUESTION_TYPES}
    candidates = [
        {code: questions[number:: role.candidate_count] for code, questions in by_type.items()}
        for number in range(role.candidate_count)
    ]
    return [candidate for candidate in candidates if any(candidate.values())]
