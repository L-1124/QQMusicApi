"""专辑 Web 路由契约."""

from qqmusic_api.modules.album import AlbumApi

from ..routing.route_types import PUBLIC_300, WebRoute
from ._helpers import R

# TODO: 补齐 AlbumApi.get_new_album, fav_album, del_fav_album 路由.
ROUTES: tuple[WebRoute, ...] = (
    R(AlbumApi.get_detail, "/album/{value}/detail", cache=PUBLIC_300),
    R(
        AlbumApi.get_song,
        "/album/{value}/songs",
        cache=PUBLIC_300,
    ),
)
