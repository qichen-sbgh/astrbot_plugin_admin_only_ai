from __future__ import annotations

from astrbot.api import logger
from astrbot.api.event import AstrMessageEvent, MessageChain, filter
from astrbot.api.star import Context, Star


class AdminOnlyAIPlugin(Star):
    """Only AstrBot administrators may start AI (LLM) requests."""

    def __init__(self, context: Context, config: dict | None = None) -> None:
        super().__init__(context)
        config = config or {}
        self.notify_on_block = bool(config.get("notify_on_block", False))
        self.notify_message = str(
            config.get("notify_message", "仅管理员可以使用 AI 对话。")
        )

    @filter.on_llm_request()
    async def restrict_ai_to_admins(
        self, event: AstrMessageEvent, req
    ) -> None:
        # AstrBot resolves admins_id into event.role before this hook runs.
        if event.is_admin():
            return
        # WebChat is only reachable through the authenticated dashboard.
        if event.get_platform_name() == "webchat":
            return

        logger.debug(
            "[admin_only_ai] blocked non-admin LLM request from %s",
            event.get_sender_id(),
        )
        if self.notify_on_block:
            await event.send(MessageChain().message(self.notify_message))
        event.stop_event()
