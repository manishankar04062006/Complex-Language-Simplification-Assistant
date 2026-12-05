
import re
import textstat


def get_sentences(text):
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s.strip() for s in sentences if s.strip()]


def get_words(text):
    return re.findall(r"\b[a-zA-Z']+\b", text)


def analyze_text(text):

    if not text or not text.strip():
        return None

    sentences = get_sentences(text)
    words = get_words(text)

    total_words = len(words)
    total_sentences = len(sentences)

    syllables = textstat.syllable_count(text)

    avg_sentence_length = (
        total_words / total_sentences if total_sentences else 0
    )

    avg_word_length = (
        sum(len(word) for word in words) / total_words
        if total_words else 0
    )

    readability_score = textstat.flesch_reading_ease(text)
    grade_level = textstat.flesch_kincaid_grade(text)

    complex_words = [
        word for word in words
        if textstat.syllable_count(word) >= 3
    ]

    long_sentences = [
        sentence for sentence in sentences
        if len(get_words(sentence)) > 20
    ]

    if readability_score >= 70:
        difficulty = "Easy"
    elif readability_score >= 50:
        difficulty = "Medium"
    else:
        difficulty = "Difficult"

    return {
        "total_words": total_words,
        "total_sentences": total_sentences,
        "total_syllables": syllables,
        "average_sentence_length": round(avg_sentence_length, 2),
        "average_word_length": round(avg_word_length, 2),
        "readability_score": round(readability_score, 2),
        "grade_level": round(grade_level, 2),
        "difficulty": difficulty,
        "complex_words": complex_words,
        "long_sentences": long_sentences,
        "sentences": sentences
    }
