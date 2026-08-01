"""Browser identity helpers (no password login)."""

from auth.auth import get_or_create_browser_user, update_display_name

__all__ = ["get_or_create_browser_user", "update_display_name"]