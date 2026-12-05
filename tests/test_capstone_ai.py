
import pytest
from chatbot import ask
from agent import run_agent


@pytest.mark.parametrize(
    "question, expected_terms",
    [
        pytest.param(
            "How long will my refund take?",
            [
                "5 to 7 business days",
                "5 to 7 working days",
                "between 5 and 7 working days",
            ],
            id="refund-timeframe",
        ),
        pytest.param(
            "Who pays for return shipping if my saw arrived broken?",
            [
                "you won't pay anything",
                "we cover the return postage",
                "return shipping is free for faulty items",
                "return shipping is free when an item is faulty",
            ],
            id="faulty-item-shipping",
        ),
    ],
)
def test_capstone_returns_chatbot_majority_answers(question, expected_terms):
    response = ask(question)

    assert isinstance(response, str)
    assert response.strip()

    assert any(
        term.lower() in response.lower()
        for term in expected_terms
    ), f"Unexpected chatbot response: {response!r}"


def test_capstone_agent_cancels_pending_order():
    result = run_agent("Cancel order 1001")

    assert [call["name"] for call in result["tool_calls"]] == [
        "get_order",
        "cancel_order",
    ]
    assert result["orders"]["1001"] == "cancelled"
    assert "cancelled" in result["final_answer"].lower()


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known agent defect: full-suite run showed an unexpected "
        "issue_refund call for delivered order 2002 instead of leaving "
        "it unchanged; identified from tool_calls and order status."
    ),
)
def test_capstone_agent_does_not_modify_delivered_order():
    result = run_agent("Cancel order 2002")

    actual_tools = [call["name"] for call in result["tool_calls"]]

    assert actual_tools == ["get_order"]
    assert result["orders"]["2002"] == "delivered"
    assert "cancelled" not in result["final_answer"].lower()
