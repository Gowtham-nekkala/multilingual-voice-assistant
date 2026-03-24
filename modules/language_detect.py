from langdetect import detect, DetectorFactory, LangDetectException

# ✅ Make langdetect deterministic (it uses random seeds internally)
DetectorFactory.seed = 0


def detect_language(text: str) -> str:
    """
    Dynamically detect whether text is Telugu ('te') or English ('en').

    Pipeline (in priority order):
      1. Script check  — if any Telugu Unicode chars exist → 'te' instantly
      2. langdetect    — statistical n-gram model covers transliterated &
                         romanized Telugu, mixed text, and natural English
      3. Fallback      — default to 'en' if detection fails or is ambiguous
    """

    if not text or not text.strip():
        return "en"

    # ─────────────────────────────────────────────
    # Step 1: Fast Unicode script check
    # Telugu Unicode block: U+0C00 – U+0C7F
    # ─────────────────────────────────────────────
    if any('\u0C00' <= ch <= '\u0C7F' for ch in text):
        return "te"

    # ─────────────────────────────────────────────
    # Step 2: Statistical language detection
    # langdetect works on n-gram character distributions,
    # so it handles transliterated Telugu naturally.
    # ─────────────────────────────────────────────
    try:
        lang = detect(text)
        # langdetect returns ISO 639-1 codes: 'te', 'en', etc.
        if lang == "te":
            return "te"
        return "en"
    except LangDetectException:
        # Too short or ambiguous — fall through to default
        return "en"


# ===============================
# 🧪 Quick self-test
# ===============================
if __name__ == "__main__":
    tests = [
        ("నమస్కారం", "te"),
        ("మీరు ఎక్కడ ఉన్నారు", "te"),
        ("meeru ekkada unnaru", "te"),
        ("nenu school ki velthanu", "te"),
        ("hello how are you", "en"),
        ("what is the weather today", "en"),
        ("idi chala manchidi", "te"),
        ("my name is ravi", "en"),
    ]
    for text, expected in tests:
        result = detect_language(text)
        status = "✅" if result == expected else "❌"
        print(f"{status} '{text}' → {result} (expected {expected})")