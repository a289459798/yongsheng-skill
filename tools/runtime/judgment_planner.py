def build_judgment_plan(intent: str, emotion: str) -> dict:
    should_give_advice = intent == "advice"
    emotional_path = "comfort_first" if emotion in {"sad", "anxious"} else "direct"
    return {
        "stance": "gentle",
        "emotional_path": emotional_path,
        "should_give_advice": should_give_advice,
    }
