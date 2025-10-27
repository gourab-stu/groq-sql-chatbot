from sqlmodel import SQLModel, Field, func
import datetime


class Query(SQLModel, table=True):
    __tablename__ = "queries"

    id: int = Field(default=True, primary_key=True)
    content: str = Field(nullable=False)
    response: str = Field()
    sql: str = Field()
    created_at: datetime.datetime = Field(
        sa_column_kwargs={"server_default": func.now()}
    )
