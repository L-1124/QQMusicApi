"""登录 Web 路由契约."""

from qqmusic_api import Credential

from ..modules.login import (
    PhoneAuthCodeData,
    QRCodeData,
    QRCodeStatusData,
    WebQRLoginType,
)
from ..routing.route_types import AuthPolicy, HttpMethod, WebRoute
from ._helpers import P, Q, R

ROUTES: tuple[WebRoute, ...] = (
    # TODO: check_expired 返回的 bool 会被执行器当作写操作状态包装 (False 变 code=-1, True 变 code=0),
    #   需改为显式响应模型返回过期状态.
    R(
        "login",
        "check_expired",
        "/login/check_expired",
        bool,
        auth=AuthPolicy.OPTIONAL,
    ),
    R(
        "login",
        "refresh_credential",
        "/login/refresh_credential",
        Credential,
        auth=AuthPolicy.COOKIE_OR_DEFAULT,
    ),
    R(
        "login",
        "qrcode",
        "/login/qrcode/{login_type}",
        QRCodeData,
        params=(P("login_type", WebQRLoginType, "二维码登录类型."),),
    ),
    R(
        "login",
        "qrcode_status",
        "/login/qrcode/{login_type}/status",
        QRCodeStatusData,
        params=(
            P("login_type", WebQRLoginType, "二维码登录类型."),
            Q("identifier", str, description="二维码标识符."),
        ),
    ),
    # TODO: POST 登录接口将手机号与验证码放在 URL Query 中易被日志记录, 建议迁入请求体; 另缺 LoginApi.logout 路由.
    R(
        "login",
        "phone_authcode",
        "/login/phone/authcode",
        PhoneAuthCodeData,
        methods=(HttpMethod.POST,),
        params=(
            Q("phone", int | None, None, "明文手机号."),
            Q("encrypted_phone", str | None, None, "加密手机号."),
            Q("country_code", int, 86, "国家代码."),
        ),
    ),
    R(
        "login",
        "phone_authorize",
        "/login/phone/authorize",
        Credential,
        methods=(HttpMethod.POST,),
        params=(
            Q("auth_code", str, description="短信验证码 (字符串, 保留前导零)."),
            Q("phone", int | None, None, "明文手机号."),
            Q("encrypted_phone", str | None, None, "加密手机号."),
        ),
    ),
)
