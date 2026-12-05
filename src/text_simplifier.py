
import re

WORD_REPLACEMENTS = {
    "utilize": "use",
    "utilizes": "uses",
    "utilized": "used",
    "approximately": "about",
    "demonstrate": "show",
    "demonstrates": "shows",
    "demonstrated": "showed",
    "commence": "start",
    "commenced": "started",
    "terminate": "end",
    "terminated": "ended",
    "obtain": "get",
    "obtainable": "available",
    "assistance": "help",
    "additional": "more",
    "sufficient": "enough",
    "require": "need",
    "requires": "needs",
    "required": "needed",
    "purchase": "buy",
    "purchased": "bought",
    "numerous": "many",
    "individuals": "people",
    "individual": "person",
    "comprehend": "understand",
    "comprehension": "understanding",
    "difficult": "hard",
    "facilitate": "help",
    "methodology": "method",
    "methodologies": "methods",
    "endeavor": "try",
    "endeavour": "try",
    "approximately": "about",
    "consequently": "so",
    "therefore": "so",
    "prior": "before",
    "subsequent": "later",
    "commonly": "usually",
    "assistance": "help"
}


def replace_difficult_words(text):

    for complex_word, simple_word in WORD_REPLACEMENTS.items():

        pattern = r"\b" + re.escape(complex_word) + r"\b"

        text = re.sub(
            pattern,
            simple_word,
            text,
            flags=re.IGNORECASE
        )

    return text


def split_long_sentences(text):

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    result = []

    for sentence in sentences:

        words = sentence.split()

        if len(words) > 24:

            parts = re.split(
                r',\s*(?:and|but|because|although|which|while|so)\s+',
                sentence,
                maxsplit=1,
                flags=re.IGNORECASE
            )

            if len(parts) == 2:
                first = parts[0].strip()
                second = parts[1].strip()

                if first and second:
                    first = first.rstrip(",; ")
                    result.append(first + ".")
                    result.append(second[0].upper() + second[1:])

                else:
                    result.append(sentence)

            else:
                result.append(sentence)

        else:
            result.append(sentence)

    return " ".join(result)


def simplify_text(text):

    if not text or not text.strip():
        return ""

    text = replace_difficult_words(text)

    text = split_long_sentences(text)

    return text
