from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Dict, Any

from ..core.database import engine


async def execute_query(sql_query: str) -> List[Dict[str, Any]] | None:
    try:
        async with AsyncSession(engine) as db:
            if sql_query.lower().startswith("select"):
                result = await db.execute(text(sql_query))
            else:
                await db.execute(text(sql_query))
                result = None
            await db.commit()
            # print(result)

        if result:
            columns = result.keys()
            rows = []

            for row in result:
                row_dict = {}
                for i, column in enumerate(columns):
                    value = row[i]
                    if hasattr(value, "isoformat"):
                        value = value.isoformat()
                    # elif isinstance(value, (bytes, bytearray)):
                    #     value = value.decode("utf-8", errors="ignore")
                    row_dict[column] = value
                rows.append(row_dict)
            print(f"db result = {rows}")
            return rows

        return [{}]

    except Exception as e:
        raise Exception(f"Query execution failed: {str(e)}")
