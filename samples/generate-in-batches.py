# Excerpt from the question generator. It does not run on its own.

def split_by_weight(count: int, weights: dict) -> dict:
    """Split a count by percentages; the largest remainders get the questions left over by rounding"""
    exact = {key: count * weight / 100 for key, weight in weights.items()}
    result = {key: int(value) for key, value in exact.items()}
    for key in sorted(exact, key=lambda k: exact[k] - result[k], reverse=True)[: count - sum(result.values())]:
        result[key] += 1
    return result


def generate_type(context: str, multiplier: int, question_type: str, count: int) -> list:
    """Generate the questions of one type in batches. Each request lists the earlier questions to avoid repetition."""
    plan = [kind for kind, number in split_by_weight(count, DIFFICULTY[multiplier]).items() for _ in range(number)]
    questions, failures = [], 0
    while len(questions) < count:
        kinds = plan[len(questions): len(questions) + BATCH_SIZE]
        wanted = "\n".join(f"{i}. {kind}: {KINDS[kind]}" for i, kind in enumerate(kinds, 1))
        earlier = "\n".join(f"- {q['question']}" for q in questions) or "none"
        batch = ask(
            f"{context}\nType of question: {question_type.replace('_', ' ')} ({TYPE_HINTS[question_type]})\n"
            f"Write {len(kinds)} questions, in this order:\n{wanted}\n\n"
            f"Already asked, do not repeat these topics:\n{earlier}"
        )
        known = {q["question"].lower() for q in questions}
        new = [q for q in batch if q["question"].lower() not in known][: len(kinds)]
        if not new:
            failures += 1
            if failures == MAX_FAILURES:
                raise GenerationError(f"The model returned no usable questions for {question_type}")
        questions += new
    return questions
