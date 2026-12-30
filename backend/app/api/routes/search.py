
from datetime import date
from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.services.company_search import get_filter_options, search_companies


router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)


@router.get("/filters")
def filters():
    return get_filter_options()


@router.get("/search")
def search(
    q: Optional[str] = Query(None, max_length=200),

    state: Optional[str] = Query(None),
    status: Optional[str] = Query(None),

    incorporated_from: Optional[date] = Query(None),
    incorporated_to: Optional[date] = Query(None),

    min_paid_up_capital: Optional[float] = Query(None, ge=0),
    max_paid_up_capital: Optional[float] = Query(None, ge=0),

    page: int = Query(1, ge=1),
    page_size: int = Query(25, ge=1, le=100)
):
    try:
        return search_companies(
            query=q,
            state=state,
            status=status,
            incorporated_from=(
                incorporated_from.isoformat()
                if incorporated_from else None
            ),
            incorporated_to=(
                incorporated_to.isoformat()
                if incorporated_to else None
            ),
            min_paid_up_capital=min_paid_up_capital,
            max_paid_up_capital=max_paid_up_capital,
            page=page,
            page_size=page_size
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
