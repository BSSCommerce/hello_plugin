"""Routes for Hello Community plugin."""

from __future__ import annotations

from fastapi import APIRouter, Request

from core.plugin_sdk.registry import get_registry
from core.template_env import get_templates

router = APIRouter(prefix="/hello-community", tags=["hello-community"])


@router.get("", include_in_schema=False)
async def hello_community_page(request: Request):
    registry = get_registry()
    return get_templates().TemplateResponse(
        request=request,
        name="hello_community.html",
        context={
            "request": request,
            "user": None,
            "active_page": "hello_community",
            "plugin_menu_items": registry.all_menu_items,
        },
    )
