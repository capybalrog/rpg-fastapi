import re

from app.core.bad_patterns import BAD_PATTERNS
from app.core.magic_strings import OTHER


class BadWordFilter:
    """Замена словес нечестивых на кряканье благородное!"""

    def __init__(self):
        self.bad_patterns: list[str] = BAD_PATTERNS
        self.bad_regex: re.Pattern = self._compile_patterns()

    def _compile_patterns(self) -> re.Pattern:
        combined: str = "|".join(self.bad_patterns)
        return re.compile(combined, re.IGNORECASE | re.UNICODE)

    def filter_text(self, text: str, replace_char: str = OTHER["duck"]) -> str:
        def replace_match(match: re.Match) -> str:
            bad_word = match.group()
            if len(replace_char) == 1:
                return replace_char * len(bad_word)
            return replace_char

        return self.bad_regex.sub(replace_match, text)


def replace_bad_words(text):
    """Вызов фильтрации. Для импортирования."""
    return BadWordFilter().filter_text(text)
