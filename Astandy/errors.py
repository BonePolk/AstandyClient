"""Exceptions raised by RPC calls and the response parser."""
from .error_codes import RPC_ERROR_DESCRIPTIONS


class AstandyRPCException(Exception):
    """A server-reported error, preserving the original protobuf in args[0]."""

    def __init__(self, error, *, request_id=None, service=None, method=None):
        super().__init__(error)
        self.error = error
        self.code = int(error.code)
        self.at = error.at
        self.properties = dict(error.properties)
        self.description = RPC_ERROR_DESCRIPTIONS.get(
            self.code, "Unknown RPC error."
        )
        self.request_id = request_id
        self.service = service
        self.method = method

    def __str__(self):
        location = f" ({self.service}.{self.method})" if self.service else ""
        return f"RPC {self.code}{location}: {self.description}"


class AstandyRPCTimeoutError(TimeoutError):
    """The request did not complete within its total timeout."""

    def __init__(self, target, request_id, timeout):
        self.service = target.service
        self.method = target.method
        self.request_id = request_id
        self.timeout = timeout
        super().__init__(
            f"RPC {self.service}.{self.method} timed out after {timeout} seconds"
        )


class AstandyConnectionError(ConnectionError):
    """An RPC could not be sent or its connection was lost."""

    def __init__(self, message, *, request_id=None, service=None, method=None):
        super().__init__(message)
        self.request_id = request_id
        self.service = service
        self.method = method


class SomniaAPIError(RuntimeError):
    """A Somnia API request failed or returned an invalid response."""

    def __init__(self, message, *, status=None, path=None, detail=None):
        super().__init__(message)
        self.status = status
        self.path = path
        self.detail = detail
