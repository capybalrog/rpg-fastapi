class MissingEnvVariableError(Exception):
    """Исключение при отсутствии переменных окружения."""


class WrongApiAnswerError(Exception):
    """Исключение при ошибке запроса к API."""
