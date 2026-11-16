from typing import Annotated

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from src.db import get_db
from src.service_layer import search_work_updates
from src.templates import templates
from src.utils import sort_work_updates_by_date


router = APIRouter(prefix="/search", tags=["search"])


@router.get("")
def search_page(request: Request, db: Annotated[Session, Depends(get_db)], q: str = ""):
    """
    GET Route to render search page
    """
    q = q.strip()
    search_results = []
    # Step 1: Check if search query is passed and valid
    if len(q) >= 3:
        # Step 2: Perform search operation
        search_results = search_work_updates(session=db, query=q)
        search_results = [result.to_dict() for result in search_results]
        search_results = sort_work_updates_by_date(search_results)
    # Check if request is via HTMX
    is_htmx = bool(request.headers.get("HX-Request"))
    if is_htmx:
        return templates.TemplateResponse(
            request=request,
            name="_search_results.html",
            context={
                "q": q,
                "updates_list": search_results,
            }
        )
    return templates.TemplateResponse(
        request=request,
        name="search.html",
        context={
            "q": q,
            "updates_list": search_results,
        },
    )
