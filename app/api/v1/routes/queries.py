from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ....core.database import get_db_session
from ....exceptions import SQLGenerationException
from ....models import Query
from ....schemas import LLMResponse, Queries
from ....services import database, llm


router = APIRouter(prefix="/queries", tags=["queries", "messages", "chats"])


@router.get("/", status_code=status.HTTP_200_OK, response_model=Queries)
async def get_all_queries():
    pass


@router.post("/", status_code=status.HTTP_200_OK)
async def post_queries(query: Query, db: AsyncSession = Depends(get_db_session)):
    try:
        user_query = query.content
        llm_response = await llm.send_query(user_query)
        db_response = await database.execute_query(llm_response.query)
        res = LLMResponse(**llm_response.model_dump())
        res.db_response = db_response
        query.response = str(res)
        await db.add(query)
        await db.commit()
        await db.refresh(query)
        return query
    except SQLGenerationException as e:
        return HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=e.message
        )
    except Exception as e:
        print(e)
        return HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="internal server error, check terminal for details",
        )
