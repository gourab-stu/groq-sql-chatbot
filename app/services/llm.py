from groq import Groq
import json

from ..core.config import settings
from ..exceptions import SQLGenerationException
from ..schemas import LLMResponse


client = Groq(api_key=settings.GROQ_API_KEY)
model = settings.GROQ_MODEL


async def send_query(user_query: str) -> LLMResponse:
    try:
        llm_response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a SQL expert. Generate structured SQL queries from natural language descriptions with proper syntax validation and metadata.",
                },
                {"role": "user", "content": user_query},
            ],
            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "sql_query_generation",
                    "schema": LLMResponse.model_json_schema(),
                },
            },
        )

        llm_response = llm_response.choices[0].message.content

        formatted_validated_response = LLMResponse.model_validate(
            json.loads(llm_response)
        )
        print(f"llm response = \n{formatted_validated_response.dict()}")
        return formatted_validated_response

    except Exception as e:
        raise SQLGenerationException(message=f"Failed to generate SQL: {str(e)}")
