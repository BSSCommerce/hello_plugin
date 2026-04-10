"""Hello Community plugin - sample community extension page."""

from __future__ import annotations

from fastapi import APIRouter

from core.plugin_sdk.base import MenuItem, PluginBase, PluginMeta
from hello_plugin.router import router


class HelloCommunityPlugin(PluginBase):
    def meta(self) -> PluginMeta:
        return PluginMeta(
            name="hello_community",
            version="0.1.0",
            description="Simple demo page for community plugin development",
            author="community",
        )

    def routers(self) -> list[APIRouter]:
        return [router]

    def menu_items(self) -> list[MenuItem]:
        return [
            MenuItem(
                label="Hello Community",
                url="/hello-community",
                icon="users",
                order=34,
                key="hello_community",
                parent_key="community",
            )
        ]
