"""QQMusic API 公开入口."""

from .core.client import Client

# TODO: 同步导出 SignatureRequiredError.
from .core.exceptions import (
    ApiDataError,
    ApiException,
    BaseApiException,
    CgiApiException,
    CredentialExpiredError,
    CredentialInvalidError,
    CredentialRefreshError,
    GlobalApiError,
    HTTPError,
    LoginAccountRestrictedError,
    LoginAuthExpiredError,
    LoginDeviceLimitError,
    LoginError,
    LoginRateLimitError,
    NetworkError,
    RatelimitedError,
    TimeoutNetworkError,
)
from .core.versioning import Platform
from .models.request import Credential

__version__ = "0.9.0"

__all__ = [
    "ApiDataError",
    "ApiException",
    "BaseApiException",
    "CgiApiException",
    "Client",
    "Credential",
    "CredentialExpiredError",
    "CredentialInvalidError",
    "CredentialRefreshError",
    "GlobalApiError",
    "HTTPError",
    "LoginAccountRestrictedError",
    "LoginAuthExpiredError",
    "LoginDeviceLimitError",
    "LoginError",
    "LoginRateLimitError",
    "NetworkError",
    "Platform",
    "RatelimitedError",
    "TimeoutNetworkError",
    "__version__",
]
