from typing import List

CRISIS_KEYWORDS: List[str]=[
    "suicidal", "suicide","kill myself","want to die","hopeless","worthless",
    "can't go on", "give up", "ending it all","no reason to live"
]

SAFETY_MESSAGE=(
    "I m really sorry you’re dealing with something this heavy."
    "You are not alone in this, even if it feels like it right now"
    "You dont have to carry everything by yourself — I am here to listen."
    "You deserve support and care, and things can get better even if it doesnt seem like it at the moment"
    "If immediate help is needed (India)"
    "AASRA Helpline: 91-9820466726"
)


def contains_crisis_keywords(text:str) -> bool:
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in CRISIS_KEYWORDS)

