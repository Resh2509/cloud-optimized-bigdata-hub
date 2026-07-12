from fastapi import APIRouter

from api.database import execute_query
from api.queries import REVENUE_QUERY

router = APIRouter()


@router.get("/")

def revenue():

    df = execute_query(REVENUE_QUERY)

    return df.to_dict(orient="records")