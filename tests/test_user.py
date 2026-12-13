"""用户模块测试."""

import pytest

from qqmusic_api import Client
from qqmusic_api.models.user import (
    UserCreatedSonglistResponse,
    UserFavAlbumResponse,
    UserFavMvResponse,
    UserFavSonglistResponse,
)


async def test_get_homepage(client: Client) -> None:
    """测试未传凭证时主页接口自动补占位凭证."""
    result = await client.user.get_homepage(euin="7eEFNeSlNKns")
    assert result.base_info.encrypted_uin


async def test_get_music_gene(client: Client) -> None:
    """测试获取用户音乐基因模型."""
    result = await client.user.get_music_gene(euin="7eEFNeSlNKns")
    assert result.user_info_card.nick_name


async def test_relation_response_models_with_login(authenticated_client: Client) -> None:
    """测试关系接口返回可消费结果."""
    follow_singers = await authenticated_client.user.get_follow_singers(
        euin=authenticated_client.credential.encrypt_uin,
    )
    fans = await authenticated_client.user.get_fans(
        euin=authenticated_client.credential.encrypt_uin,
    )
    friends = await authenticated_client.user.get_friend()
    follow_users = await authenticated_client.user.get_follow_user(
        euin=authenticated_client.credential.encrypt_uin,
    )
    assert follow_singers.total >= 0
    assert fans.total >= 0
    assert friends.has_more in (True, False)
    assert follow_users.total >= 0


async def test_get_vip_info_with_login(authenticated_client: Client) -> None:
    """测试获取 VIP 信息模型."""
    result = await authenticated_client.user.get_vip_info()
    assert result.max_dir_num > 0
    assert result.max_song_num > 0
    assert result.userinfo.music_level >= 0
    assert result.svip >= 0
    assert result.star >= 0
    assert result.ystar >= 0
    assert result.identity.vip >= 0
    assert result.identity.huge_vip >= 0
    assert result.identity.year_flag >= 0
    assert result.identity.huge_year_flag >= 0
    assert result.identity.eight >= 0
    assert result.identity.level >= 0


async def test_get_created_songlist_with_login(authenticated_client: Client) -> None:
    """测试获取用户创建歌单列表模型."""
    result = await authenticated_client.user.get_created_songlist(
        uin=authenticated_client.credential.musicid,
        credential=authenticated_client.credential,
    )
    assert result.total >= 0
    assert result.finished in (True, False)
    assert result.playlists is not None


async def test_get_fav_song_with_login(authenticated_client: Client) -> None:
    """测试获取用户收藏歌曲列表模型."""
    result = await authenticated_client.user.get_fav_song(
        euin=authenticated_client.credential.encrypt_uin,
        credential=authenticated_client.credential,
        num=5,
        page=1,
    )
    assert result.total >= len(result.songs)
    assert result.info.id >= 0


async def test_get_fav_songlist_with_login(authenticated_client: Client) -> None:
    """测试获取用户收藏歌单列表模型."""
    result = await authenticated_client.user.get_fav_songlist(
        euin=authenticated_client.credential.encrypt_uin,
        credential=authenticated_client.credential,
        num=5,
        page=1,
    )
    assert result.total >= 0
    assert result.hasmore in (0, 1)
    assert result.playlists is not None


async def test_get_fav_album_with_login(authenticated_client: Client) -> None:
    """测试获取用户收藏专辑列表模型."""
    result = await authenticated_client.user.get_fav_album(
        euin=authenticated_client.credential.encrypt_uin,
        credential=authenticated_client.credential,
        num=5,
        page=1,
    )
    assert result.total >= 0
    assert result.hasmore in (0, 1)
    assert result.albums is not None


async def test_get_fav_mv_with_login(authenticated_client: Client) -> None:
    """测试获取用户收藏 MV 列表模型."""
    result = await authenticated_client.user.get_fav_mv(
        euin=authenticated_client.credential.encrypt_uin,
        credential=authenticated_client.credential,
        num=5,
        page=1,
    )
    assert result.code == 0
    assert result.sub_code == 0
    assert result.mv_list is not None


@pytest.mark.parametrize("sub_code_key", ["subCode", "subcode"])
def test_fav_mv_response_accepts_subcode_spellings(sub_code_key: str) -> None:
    """测试收藏 MV 响应兼容子返回码键名的两种大小写拼写."""
    result = UserFavMvResponse.model_validate({"code": 0, sub_code_key: 0, "msg": "", "mvlist": []})
    assert result.sub_code == 0


def test_user_list_responses_accept_empty_or_omitted_lists() -> None:
    """测试用户创建/收藏列表响应兼容空列表与上游省略列表字段."""
    fav_album_omitted = UserFavAlbumResponse.model_validate(
        {"number": 0, "hasmore": 0, "total": 0, "hide": False},
    )
    assert fav_album_omitted.albums == []
    assert fav_album_omitted.failed_album_ids == []

    fav_album_empty = UserFavAlbumResponse.model_validate(
        {"number": 0, "hasmore": 0, "total": 0, "hide": False, "v_list": [], "v_failAlbumId": []},
    )
    assert fav_album_empty.albums == []
    assert fav_album_empty.failed_album_ids == []

    created_empty = UserCreatedSonglistResponse.model_validate(
        {"total": 0, "bFinish": True, "v_playlist": []},
    )
    assert created_empty.playlists == []
    assert created_empty.deleted_ids == []

    fav_songlist_omitted = UserFavSonglistResponse.model_validate(
        {"number": 0, "hasmore": 0, "total": 0, "hide": False},
    )
    assert fav_songlist_omitted.playlists == []
    assert fav_songlist_omitted.deleted_ids == []
    assert fav_songlist_omitted.failed_ids == []


async def test_fav_songlist_with_login(authenticated_client: Client) -> None:
    """测试收藏和取消收藏歌单 (自收自取, 不残留账号状态)."""
    songlist_id = 9578424174
    assert await authenticated_client.user.fav_songlist(songlist_id) is True
    assert await authenticated_client.user.unfav_songlist(songlist_id) is True


async def test_dislike_song_with_login(authenticated_client: Client) -> None:
    """测试不喜欢和取消不喜欢歌曲."""
    song_id = 398282803
    assert await authenticated_client.user.add_dislike(1, [song_id]) is True
    assert await authenticated_client.user.cancel_dislike(1, [song_id]) is True


async def test_get_dislike_list_with_login(authenticated_client: Client) -> None:
    """测试获取用户不喜欢列表."""
    result = await authenticated_client.user.get_dislike_list(cmd=3)
    assert result.songs is not None


async def test_cancel_all_dislike_song_with_login(authenticated_client: Client) -> None:
    """测试清空所有不喜欢歌曲."""
    assert await authenticated_client.user.cancel_all_dislike_song() is True
