from __future__ import annotations

from typing import Optional


class ScreenshotAPIError(Exception):
    """Any failed call. ``code`` is the package's own word for the kind of error."""

    #: The API's ``code``, such as ``SCREENSHOT_FAILED``. ``None`` if it sent none.
    api_code: Optional[str] = None
    #: What to do about it, in a sentence. ``None`` if the answer doesn't say.
    fix: Optional[str] = None
    #: Whether the same call may work later without a change. ``None`` if not said.
    retryable: Optional[bool] = None

    def __init__(self, message: str, status: int, code: str) -> None:
        super().__init__(message)
        self.status = status
        self.code = code


class AuthenticationError(ScreenshotAPIError):
    def __init__(self, message: str) -> None:
        super().__init__(message, 401, "authentication_error")


class InsufficientCreditsError(ScreenshotAPIError):
    def __init__(self, message: str, balance: int) -> None:
        super().__init__(message, 402, "insufficient_credits")
        self.balance = balance


class InvalidAPIKeyError(ScreenshotAPIError):
    def __init__(self, message: str) -> None:
        super().__init__(message, 403, "invalid_api_key")


class ScreenshotFailedError(ScreenshotAPIError):
    def __init__(self, message: str) -> None:
        super().__init__(message, 500, "screenshot_failed")


class NetworkError(ScreenshotAPIError):
    def __init__(self, message: str) -> None:
        super().__init__(message, 0, "network_error")
