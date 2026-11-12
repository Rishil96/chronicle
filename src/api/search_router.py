from fastapi import APIRouter, Request

from src.templates import templates


router = APIRouter(prefix="/search", tags=["search"])


@router.get("")
def search_page(request: Request, q: str = ""):
    """
    GET Route to render search page
    """
    return templates.TemplateResponse(
        request=request,
        name="search.html",
        context={"q": q.strip()},
    )
