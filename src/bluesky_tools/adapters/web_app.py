from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from bluesky_tools.domain.controller import SearchController

TEMPLATES_DIR = Path(__file__).parent.parent / "templates"


def create_app(controller: SearchController) -> FastAPI:
    app = FastAPI()
    templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

    @app.get("/", response_class=HTMLResponse)
    def home(request: Request) -> HTMLResponse:
        return templates.TemplateResponse(request, "search.html", {"results": None})

    @app.post("/search", response_class=HTMLResponse)
    def search_posts(request: Request, query: str = Form()) -> HTMLResponse:
        results = controller.ask(query)
        return templates.TemplateResponse(
            request, "search.html", {"results": results, "query": query}
        )

    return app
