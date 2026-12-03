
import pytest
from chatbot import all_answers, ask
from difflib import SequenceMatcher


# Manual ground-truth labels from the previous task.
# True = Good, False = Bad.
LABELS = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,
    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,
    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,
    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,
    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}


def rule_check(question, answer):
    """Apply simple keyword and number checks to a chatbot answer."""

    question = question.lower()
    answer = answer.lower()

    # Question 1: General items have a 30-day return window.
    if "hammer" in question:
        return (
            ("30 days" in answer or "month" in answer)
            and "refund" in answer
        )

    # Question 2: Power tools have a 14-day return window.
    if "cordless drill" in question:
        return "14 days" in answer or "two weeks" in answer

    # Question 3: Refunds take 5 to 7 business days.
    if "refund" in question:
        correct_period = any(
            phrase in answer
            for phrase in (
                "5 to 7",
                "5-7",
                "between 5 and 7",
            )
        )
        correct_unit = (
            "business days" in answer
            or "working days" in answer
        )
        return correct_period and correct_unit

    # Question 4: Faulty items qualify for free return shipping.
    if "saw" in question or "return shipping" in question:
        free_shipping = (
            "free" in answer or "cover" in answer
        )
        faulty_item = any(
            word in answer
            for word in ("faulty", "broken", "damaged")
        )
        return free_shipping and faulty_item

    # Question 5: Final Sale items cannot be returned.
    if "final sale" in question:
        return (
            "cannot be returned" in answer
            or "not eligible for return" in answer
        )

    return False


# Compare the automated rules with all 20 manual labels.
@pytest.mark.parametrize(
    "item",
    all_answers(),
    ids=lambda item: item["id"],
)
def test_rule_check_matches_manual_label(item):
    expected = LABELS[item["id"]]

    actual = rule_check(
        item["question"],
        item["answer"],
    )

    assert actual == expected, (
        f"{item['id']}: rule_check returned {actual}, "
        f"but manual label was {expected}. "
        f"Answer: {item['answer']}"
    )


# Original returns-policy statements used as similarity references.
POLICY_REFERENCES = {
    "q1": (
        "Most items can be returned within 30 days of delivery "
        "for a full refund, if they are unused and in the original packaging."
    ),
    "q2": (
        "Power tools (drills, saws, sanders) can be returned within "
        "14 days of delivery, if they are unused and in the original packaging."
    ),
    "q3": (
        "Refunds go back to the original payment method within 5 to 7 "
        "business days after we receive the returned item."
    ),
    "q4": (
        "Return shipping is free if the item is faulty or we sent "
        "the wrong item. Otherwise the customer pays for return shipping."
    ),
    "q5": "Items marked Final Sale cannot be returned.",
}


# Answers scoring 0.60 or higher are accepted.
SIMILARITY_THRESHOLD = 0.60


def similarity_check(answer, reference):
    """Compare an answer with its matching policy statement."""
    return SequenceMatcher(
        None,
        answer.lower(),
        reference.lower(),
    ).ratio()


@pytest.mark.parametrize(
    "item",
    all_answers(),
    ids=lambda item: item["id"],
)
def test_similarity_matches_manual_label(item):
    reference = POLICY_REFERENCES[item["id"][:2]]

    score = similarity_check(
        item["answer"],
        reference,
    )

    actual = score >= SIMILARITY_THRESHOLD
    expected = LABELS[item["id"]]

    assert actual == expected, (
        f"{item['id']}: similarity score was {score:.3f}, "
        f"threshold was {SIMILARITY_THRESHOLD}, "
        f"expected {expected}, got {actual}. "
        f"Answer: {item['answer']}"
    )


# Ask question 1 ten times and require at least 8 acceptable answers.
def test_question_one_passes_at_least_eight_out_of_ten():
    question = "Can I return a hammer I bought 3 weeks ago?"

    acceptable_answers = [
        rule_check(question, ask(question))
        for _ in range(10)
    ]

    passed = sum(acceptable_answers)

    assert passed >= 8, (
        f"Only {passed}/10 answers passed the rule check; "
        "at least 8 are required."
    )
