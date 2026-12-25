import pytest

from matcher import FALLBACK_RESPONSE, IntentMatcher, extract_keywords, load_intents

INTENTS = load_intents()
MATCHER = IntentMatcher(INTENTS)


def matched_tag(question):
    intent = MATCHER.find_intent(question)
    return intent["tag"] if intent else None


def test_every_intent_is_complete():
    tags = [intent["tag"] for intent in INTENTS]
    assert len(tags) == len(set(tags))
    for intent in INTENTS:
        assert len(intent["patterns"]) >= 3, intent["tag"]
        assert intent["responses"] and all(intent["responses"]), intent["tag"]


def test_no_two_intents_share_the_same_keywords():
    owners = {}
    for intent in INTENTS:
        for pattern in intent["patterns"]:
            owner = owners.setdefault(extract_keywords(pattern), intent["tag"])
            assert owner == intent["tag"], pattern


@pytest.mark.parametrize(
    "tag, pattern",
    [(intent["tag"], pattern) for intent in INTENTS for pattern in intent["patterns"]],
)
def test_every_pattern_finds_its_own_intent(tag, pattern):
    assert matched_tag(pattern) == tag


@pytest.mark.parametrize(
    "question, tag",
    [
        ("hi", "greeting"),
        ("Hello!", "greeting"),
        ("thanks", "thanks"),
        ("bye", "goodbye"),
        ("what can you do?", "help"),
        ("what is a loop?", "loop"),
        ("what is oop", "object oriented programming"),
        ("what is a function in programming?", "function"),
        ("what is python", "python"),
        ("what is css used for?", "html and css"),
        ("what is a for loop", "for and while loops"),
        ("explain programming", "programming"),
        ("what is a variable", "Variable"),
        ("1GL", "generations of programming languages"),
        # Typing mistakes
        ("define algoritm", "algorithm"),
        ("what is a varible", "Variable"),
        ("what is recurssion", "recursion"),
        ("what is inheritence", "inheritance"),
    ],
)
def test_common_questions(question, tag):
    assert matched_tag(question) == tag


@pytest.mark.parametrize(
    "question",
    ["what is the capital of france?", "what is the weather today", "xyz", "what is", "???", ""],
)
def test_unknown_questions_get_the_fallback(question):
    assert MATCHER.get_response(question) == FALLBACK_RESPONSE


def test_response_belongs_to_the_matched_intent():
    intent = MATCHER.find_intent("what is a loop?")
    assert MATCHER.get_response("what is a loop?") in intent["responses"]
