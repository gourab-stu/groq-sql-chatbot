class SQLGenerationException(Exception):
    message: str
    query: str | None


class DBExecutionException(Exception):
    message: str
    table: str | None
    query: str | None
