
## [[0.9.1](https://github.com/L-1124/QQMusicApi/compare/v0.9.0..v0.9.1)] - 2026-12-13

### Bug 修复

* **(changelog)** 显示贡献者的全部 PR 链接 ([52efca6](https://github.com/L-1124/QQMusicApi/commit/52efca62dd0cdac800828cccab3b5ddd86b31a66)) by [@L-1124](https://github.com/L-1124)
* **(models)** 为用户创建/收藏列表响应模型的列表字段补充默认空列表 ([186122e](https://github.com/L-1124/QQMusicApi/commit/186122e60eead803e4f6ca8f52f8f335ae204301)) by [@120318](https://github.com/120318) in [#314](https://github.com/L-1124/QQMusicApi/pull/314)
* **(models)** 为搜索响应模型字段补充默认值, 容忍上游字段裁剪 ([f607e19](https://github.com/L-1124/QQMusicApi/commit/f607e192c65e7ff982c85d05ded9630b1ebb064a)) by [@chongya369](https://github.com/chongya369) in [#313](https://github.com/L-1124/QQMusicApi/pull/313)

### 文档更新

* **(readme)** 新增 Rust 移植版链接 ([76c79f1](https://github.com/L-1124/QQMusicApi/commit/76c79f1438cc8d87b4d42d2bafcdef9fd8c50ec0)) by [@jinzhongjia](https://github.com/jinzhongjia) in [#311](https://github.com/L-1124/QQMusicApi/pull/311)

### 贡献者

* @L-1124
* @120318 [#314](https://github.com/L-1124/QQMusicApi/pull/314)
* @chongya369 [#313](https://github.com/L-1124/QQMusicApi/pull/313)
* @jinzhongjia [#311](https://github.com/L-1124/QQMusicApi/pull/311)
* @github-actions[bot]

## [[0.9.0](https://github.com/L-1124/QQMusicApi/compare/v0.8.2..v0.9.0)] - 2026-11-07

### Bug 修复

* **(core)** 修复响应 Cookie 快照空值读取异常 ([7413b56](https://github.com/L-1124/QQMusicApi/commit/7413b56183317381c3caf29bfbba855ca642135f)) by [@L-1124](https://github.com/L-1124)
* **(songlist)** 歌单写接口按约定转换歌曲类型 ([8d46735](https://github.com/L-1124/QQMusicApi/commit/8d46735266ef81c5fbeccff15ddd211f7f966be6)) by [@tianfangyetan1](https://github.com/tianfangyetan1) in [#306](https://github.com/L-1124/QQMusicApi/pull/306)

### 功能更新

* **(singer)** 新增 MV 标签接口并为专辑与 MV 列表支持分类筛选参数 ([71a6231](https://github.com/L-1124/QQMusicApi/commit/71a62316fbded84bb771d7e75bc9925ffee1fe9f)) by [@L-1124](https://github.com/L-1124)
* **(singer)** 新增歌手 MV 分类标签响应模型 ([7540eda](https://github.com/L-1124/QQMusicApi/commit/7540eda2bfb8196c609f159a6661b5bcc9762f27)) by [@L-1124](https://github.com/L-1124)
* **(songlist)** 新增歌单歌曲排序接口及 Web 路由 ([6ae0164](https://github.com/L-1124/QQMusicApi/commit/6ae01646f3ef4defa94baa32104e08771891b02f)) by [@tianfangyetan1](https://github.com/tianfangyetan1) in [#307](https://github.com/L-1124/QQMusicApi/pull/307)

### 功能重构

* **(pagination)** 优化延续翻页参数构建并为分页器设置默认页数上限 ([27861e5](https://github.com/L-1124/QQMusicApi/commit/27861e51432ea6b6e88dc35c4e8c8e239c0339e8)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @tianfangyetan1 [#306](https://github.com/L-1124/QQMusicApi/pull/306) [#307](https://github.com/L-1124/QQMusicApi/pull/307)
* @github-actions[bot]

## [[0.8.2](https://github.com/L-1124/QQMusicApi/compare/v0.8.1..v0.8.2)] - 2026-10-05

### Dep-bump

* **(deps)** update dependencies via uv lock --upgrade ([70723ae](https://github.com/L-1124/QQMusicApi/commit/70723ae35e744c6aa190d10b79bf661ca66c5cdf)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(singer)** 歌手主页 Tab 接口支持专辑分类筛选与视频标签扩展参数 ([e36aa2c](https://github.com/L-1124/QQMusicApi/commit/e36aa2c23ac9ed1731505f21dd56283b6bf874f8)) by [@L-1124](https://github.com/L-1124)
* **(singer)** 歌手歌曲、专辑、MV 及主页 Tab 接口支持排序参数 ([182da5f](https://github.com/L-1124/QQMusicApi/commit/182da5f88060bdf3e9f5c70ce57b0a969bf61819)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* **(singer)** 结构化歌手主页 Tab 响应模型 ([399efda](https://github.com/L-1124/QQMusicApi/commit/399efda9b1e1b667172066d25135573d3b21117e)) by [@L-1124](https://github.com/L-1124)
* **(web)** 收敛纯转发路由至 endpoint 形式 ([d28a46f](https://github.com/L-1124/QQMusicApi/commit/d28a46f39431456375cf439b47d54c695ac7eee8)) by [@L-1124](https://github.com/L-1124)
* **(web)** 清理路由 DSL 死代码与冗余 overload ([557892d](https://github.com/L-1124/QQMusicApi/commit/557892d3a719c161944989f6e4785cc3dc76a754)) by [@L-1124](https://github.com/L-1124)
* **(web)** 移除 loguru 依赖与自定义访问日志中间件 ([ed153ed](https://github.com/L-1124/QQMusicApi/commit/ed153edb4c5c2d34a9aed94b6a4bb81b87425061)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @github-actions[bot]

## [[0.8.1](https://github.com/L-1124/QQMusicApi/compare/v0.8.0..v0.8.1)] - 2026-10-04

### Bug 修复

* **(core)** 为传输层增加默认请求超时 ([86a2716](https://github.com/L-1124/QQMusicApi/commit/86a2716eddde166edcacfe511d4b9f2090f6a2bd)) by [@L-1124](https://github.com/L-1124)
* **(web)** 手机验证码路由改为 POST 提交 ([b714255](https://github.com/L-1124/QQMusicApi/commit/b714255b2a9dbef535e709659fd029b49856bbf6)) by [@L-1124](https://github.com/L-1124)
* **(web)** 参数校验失败响应返回错误详情 ([dee7e18](https://github.com/L-1124/QQMusicApi/commit/dee7e187c26a45b973759f56c7445da635e04740)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(core)** 新增 Credential.is_valid 并收编登录态判断 ([415b3ae](https://github.com/L-1124/QQMusicApi/commit/415b3aef6e3f3b7fc5092653f22c1ce0d5dc31d5)) by [@L-1124](https://github.com/L-1124)
* **(core)** 补充 py.typed 类型标记 ([2136321](https://github.com/L-1124/QQMusicApi/commit/2136321cf19796e0738f6b91243a650dd99f76a2)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* **(web)** 复用 Credential.is_valid 移除重复登录态判断 ([f8ec18d](https://github.com/L-1124/QQMusicApi/commit/f8ec18dcf9a559988ff141972b704861a3a5ef5e)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* 修正刷新凭证示例与 Web 服务启动说明 ([83e743b](https://github.com/L-1124/QQMusicApi/commit/83e743b52219471ddb399e21d6a003273f2c0bd2)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @github-actions[bot]

## [[0.8.0](https://github.com/L-1124/QQMusicApi/compare/v0.7.3..v0.8.0)] - 2026-10-04

### Bug 修复

* **(core)** 修复请求分页提取器的参数克隆冲突 ([e74d00b](https://github.com/L-1124/QQMusicApi/commit/e74d00b6cc6274676adb9855902234c6a9a9fcb1)) by [@L-1124](https://github.com/L-1124)
* **(tests)** 修复 disable_parse 移除后的测试残留并清理装饰性框线 ([39fc259](https://github.com/L-1124/QQMusicApi/commit/39fc259bdeefb3fd9f740d678a380da59e98f8da)) by [@L-1124](https://github.com/L-1124)
* **(web)** 未捕获异常统一返回 JSON 形状的 500 响应 ([95e5ab4](https://github.com/L-1124/QQMusicApi/commit/95e5ab44c79e7503df969677e5848b5b376efafa)) by [@L-1124](https://github.com/L-1124)
* **(web)** 屏蔽上游 5xx 异常细节并修正凭证快照的阻塞调用 ([2d384b0](https://github.com/L-1124/QQMusicApi/commit/2d384b021d0082dc2715c84884b36d29801ca342)) by [@L-1124](https://github.com/L-1124)
* **(web)** 修复池凭证过期判定与刷新未同锁导致的重复登录 ([4426508](https://github.com/L-1124/QQMusicApi/commit/442650810e9fe43d0a646b4dfc8f76696dbb55e5)) by [@L-1124](https://github.com/L-1124)
* **(web)** 修复调用方 Cookie 凭证被刷新并写回共享池的问题 ([4aeab21](https://github.com/L-1124/QQMusicApi/commit/4aeab216a26b873707c817457321b225a8e9d169)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(core)** Android comm 参数补充注入 traceid ([84cc613](https://github.com/L-1124/QQMusicApi/commit/84cc6131a1cd44939d63edcdde5b3b554211bc88)) by [@L-1124](https://github.com/L-1124)
* **(core)** 提升全局 Android 协议版本为 20.9.0.8 ([6ce5d7e](https://github.com/L-1124/QQMusicApi/commit/6ce5d7ef6c45cea392173c33e493d98f0f3d2913)) by [@L-1124](https://github.com/L-1124)
* **(core)** 引入声明式 Endpoint 与无客户端网关 ([116e7fd](https://github.com/L-1124/QQMusicApi/commit/116e7fdb701f6d261ac913c3636b56f188c17ced)) by [@L-1124](https://github.com/L-1124) in [#304](https://github.com/L-1124/QQMusicApi/pull/304)
* **(core)** 优化 comm 参数与设备标识语义 ([072011a](https://github.com/L-1124/QQMusicApi/commit/072011a5f5d9d60181148d79981701862906d6dc)) by [@L-1124](https://github.com/L-1124)
* **(core)** 解耦设备缓存并完善并发控制 ([2eb66c4](https://github.com/L-1124/QQMusicApi/commit/2eb66c4c1651d6f525015c8c4bf6cb72e963c814)) by [@L-1124](https://github.com/L-1124)
* **(core)** [**breaking**] 引入统一请求内核与显式流式读取 ([bc09d1c](https://github.com/L-1124/QQMusicApi/commit/bc09d1c60b1ffb093255938d63fa5a197af9939f)) by [@L-1124](https://github.com/L-1124) in [#303](https://github.com/L-1124/QQMusicApi/pull/303)
* **(device)** 完善 Android 设备档案生成 ([4c67b50](https://github.com/L-1124/QQMusicApi/commit/4c67b50bfd4a03fde786e63b4fef0a587f3f4d12)) by [@L-1124](https://github.com/L-1124)
* **(device)** 优化设备生成与 QIMEI 参数 ([f207f82](https://github.com/L-1124/QQMusicApi/commit/f207f8281e63da2b4fac4391dd7dbe10c527d68d)) by [@L-1124](https://github.com/L-1124)
* **(sound_power)** 新增音响力与听歌榜模块及 Web 路由 ([514fc3f](https://github.com/L-1124/QQMusicApi/commit/514fc3f4f1357d0b73d95f6fd37f65ec9b6d86b7)) by [@L-1124](https://github.com/L-1124)
* **(web)** 缓存未命中引入请求合并与上游失败标记熔断 ([807421d](https://github.com/L-1124/QQMusicApi/commit/807421db284db78e034d3abb1948228462d7d6e5)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* **(album)** 迁移 AlbumApi 端点至 @cgi_endpoint 并更新 Web 路由 ([7522cea](https://github.com/L-1124/QQMusicApi/commit/7522ceadc69c4be3a3aa188b45f9f3d752109797)) by [@L-1124](https://github.com/L-1124)
* **(comment)** 迁移 CommentApi 端点至 @cgi_endpoint 并更新 Web 路由 ([1565743](https://github.com/L-1124/QQMusicApi/commit/1565743030dc6bed7c2574ffc37ecb4aec93a919)) by [@L-1124](https://github.com/L-1124)
* **(core)** 让 CgiRequestData.param 默认为空字典并移除冗余空参数 ([55f7b01](https://github.com/L-1124/QQMusicApi/commit/55f7b014ea4b118d2520278db8ffda900a871bf2)) by [@L-1124](https://github.com/L-1124)
* **(core)** 彻底移除 disable_parse 选项并更新端点声明范式文档 ([5cf1a06](https://github.com/L-1124/QQMusicApi/commit/5cf1a0645f7fec6523ec05a725ab1ef161d577d1)) by [@L-1124](https://github.com/L-1124)
* **(core)** 彻底分离端点元数据与运行期覆盖契约 ([46a1a2e](https://github.com/L-1124/QQMusicApi/commit/46a1a2e143698bbf77e3c8b318ff334c491f4755)) by [@L-1124](https://github.com/L-1124)
* **(core)** 为端点装饰器增加分页类型重载与通用契约校验 ([f443e65](https://github.com/L-1124/QQMusicApi/commit/f443e6561ff5331d7023d2b538a9ace9dd1e8d6e)) by [@L-1124](https://github.com/L-1124)
* **(lyric)** 迁移 LyricApi 端点至 @cgi_endpoint 并更新 Web 路由 ([e12ae87](https://github.com/L-1124/QQMusicApi/commit/e12ae875b1170d3eb7fbcf7724a801439807166f)) by [@L-1124](https://github.com/L-1124)
* **(modules)** 为各模块端点声明 item_type 与 pager 契约并清理测试 ([8308052](https://github.com/L-1124/QQMusicApi/commit/8308052cfeee23c8bb78425d28d0bc6d997d8375)) by [@L-1124](https://github.com/L-1124)
* **(mv)** 迁移 MvApi 端点至 @cgi_endpoint 并更新 Web 路由 ([d2e383c](https://github.com/L-1124/QQMusicApi/commit/d2e383cbcb8e304931afc04bf76167cce365cc1d)) by [@L-1124](https://github.com/L-1124)
* **(recommend)** 迁移 RecommendApi 端点至 @cgi_endpoint 并更新 Web 路由 ([b97c043](https://github.com/L-1124/QQMusicApi/commit/b97c0436907e51a3ca489797e95f37de53cb1dde)) by [@L-1124](https://github.com/L-1124)
* **(search)** 迁移 SearchApi 端点至 @cgi_endpoint 并更新 Web 路由 ([25fe3eb](https://github.com/L-1124/QQMusicApi/commit/25fe3ebeac8f65119d7b5ab3bc3f3e681c4a1b01)) by [@L-1124](https://github.com/L-1124)
* **(singer)** [**breaking**] 移除 get_name_special_display 并合并至 get_info ([e293aa3](https://github.com/L-1124/QQMusicApi/commit/e293aa320f316ae9e654f90503c8a4b9186b0b91)) by [@L-1124](https://github.com/L-1124)
* **(singer)** 迁移 SingerApi 端点至 @cgi_endpoint 并更新 Web 路由 ([79af270](https://github.com/L-1124/QQMusicApi/commit/79af2704002f53f29024eb0aabd82d9917b798d4)) by [@L-1124](https://github.com/L-1124)
* **(song)** 迁移 SongApi 端点至 @cgi_endpoint 并更新 Web 路由 ([8c08868](https://github.com/L-1124/QQMusicApi/commit/8c08868cd72c633ac023635fcf4f28c58a25576d)) by [@L-1124](https://github.com/L-1124)
* **(songlist)** 迁移 SonglistApi 端点至 @cgi_endpoint 并更新 Web 路由 ([ba50d18](https://github.com/L-1124/QQMusicApi/commit/ba50d1864e69d91e6ce896cf47085745e93bed7a)) by [@L-1124](https://github.com/L-1124)
* **(top)** 迁移 TopApi 端点至 @cgi_endpoint 并更新 Web 路由 ([e2a1fee](https://github.com/L-1124/QQMusicApi/commit/e2a1fee9c7a3d5193a3b2a37b6f6b4a6bf5348de)) by [@L-1124](https://github.com/L-1124)
* **(user)** 迁移 UserApi 端点至 @cgi_endpoint 并更新 Web 路由 ([49921f6](https://github.com/L-1124/QQMusicApi/commit/49921f600cb9ede33990bffa1d85ef502c985896)) by [@L-1124](https://github.com/L-1124)
* **(web)** [**breaking**] 优化 web 端参数声明，减少冗余 ([ba95861](https://github.com/L-1124/QQMusicApi/commit/ba95861ee9391f5b5f60f89caa8d4de4af160c8b)) by [@L-1124](https://github.com/L-1124)
* **(web)** 在路由注册器中增加 Web 模块白名单校验 ([9b0bc65](https://github.com/L-1124/QQMusicApi/commit/9b0bc6590ab597db25b5da378298dfd2a6817881)) by [@L-1124](https://github.com/L-1124)

### 性能优化

* **(qimei)** 优化设备特征计算与静态参数缓存 ([e19fdf2](https://github.com/L-1124/QQMusicApi/commit/e19fdf2f2e8f25a2b3bb24c03b7db16b90a832f6)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* **(coding)** 补充声明式端点撰写指南并更新架构概览与调用流程 ([866bffb](https://github.com/L-1124/QQMusicApi/commit/866bffb6b20ef37ba81b36c7476164f9a8b8e556)) by [@L-1124](https://github.com/L-1124)
* **(examples)** 新增音响力查询与听歌时长上报示例 ([a408059](https://github.com/L-1124/QQMusicApi/commit/a40805982fd53c2db45db1e878aa9ab6934141af)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#303](https://github.com/L-1124/QQMusicApi/pull/303) [#304](https://github.com/L-1124/QQMusicApi/pull/304)
* @github-actions[bot]

## [[0.7.3](https://github.com/L-1124/QQMusicApi/compare/v0.7.2..v0.7.3)] - 2026-09-13

### Bug 修复

* **(song)** 恢复 get_song_urls 的 mid 数量上限校验 ([c358c77](https://github.com/L-1124/QQMusicApi/commit/c358c77783ef2209a83b734f86a928ba7c91b70b)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(singer)** 新增歌手名称透明 PNG 接口及演示 ([3740170](https://github.com/L-1124/QQMusicApi/commit/374017047c39dc987418450b6d513bc216499a69)) by [@Lincb522](https://github.com/Lincb522) in [#302](https://github.com/L-1124/QQMusicApi/pull/302)

### 贡献者

* @L-1124
* @Lincb522 [#302](https://github.com/L-1124/QQMusicApi/pull/302)
* @github-actions[bot]

## [[0.7.2](https://github.com/L-1124/QQMusicApi/compare/v0.7.1..v0.7.2)] - 2026-08-05

### Bug 修复

* **(routing)** 修复 add_api_route tags 参数类型不匹配 ([ee98436](https://github.com/L-1124/QQMusicApi/commit/ee984368c19bca4d164475c272b49fa136566e9e)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(search)** 为 quick_search/complete/get_hotkey 添加响应模型 ([b97549f](https://github.com/L-1124/QQMusicApi/commit/b97549fea31f3de9ce68904df932a6c4d73aff45)) by [@L-1124](https://github.com/L-1124)
* **(singer)** 支持 get_desc 接口详细数据控制参数 ([8a8c7f1](https://github.com/L-1124/QQMusicApi/commit/8a8c7f14262e5b08dc46073e84e43fc43508f392)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* **(core)** [**breaking**] 统一请求调度引擎 ([8b71333](https://github.com/L-1124/QQMusicApi/commit/8b71333835891f851a70354c313c614f558ff8e0)) by [@L-1124](https://github.com/L-1124) in [#301](https://github.com/L-1124/QQMusicApi/pull/301)

### 文档更新

* 更新 lyric.py 中的错误 docstring ([8ec78ce](https://github.com/L-1124/QQMusicApi/commit/8ec78ce3f16805ebe470b8308a96fef925cf8e56)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#301](https://github.com/L-1124/QQMusicApi/pull/301)
* @github-actions[bot]

## [[0.7.1](https://github.com/L-1124/QQMusicApi/compare/v0.7.0..v0.7.1)] - 2026-08-02

### Bug 修复

* **(Song)** 移除 SongApi 中不必要的参数说明 ([e4b02c7](https://github.com/L-1124/QQMusicApi/commit/e4b02c7b0c4ccc8b7310701985bb5c6d62e21f4f)) by [@L-1124](https://github.com/L-1124)
* **(web)** 使用 context.credential 修复 adapter 凭证读取 KeyError ([261326e](https://github.com/L-1124/QQMusicApi/commit/261326eec051e7f444296b5c461e7412c4b25bb9)) by [@L-1124](https://github.com/L-1124)
* **(web)** 修复 404 响应不符合 RESTful 规范的问题 ([9658bd5](https://github.com/L-1124/QQMusicApi/commit/9658bd54b45c8eeab75f651ba26b16e1fd1126ce)) by [@L-1124](https://github.com/L-1124)
* **(web)** 修复 Web 模块代码质量与性能问题 ([329f822](https://github.com/L-1124/QQMusicApi/commit/329f822776376aad7bd6b3ede3e9dd9e5730c77c)) by [@L-1124](https://github.com/L-1124)

### Dep-bump

* **(deps)** update dependencies via uv lock --upgrade ([943ed52](https://github.com/L-1124/QQMusicApi/commit/943ed522e8bf6d385e3a0abb77663255ea57ea25)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(comment)** 支持设置评论业务类型与子类型 ([ea6095c](https://github.com/L-1124/QQMusicApi/commit/ea6095ce89772798154cf85785a2d72ee9a57ac4)) by [@L-1124](https://github.com/L-1124)
* **(lyric)** 支持获取 AI 歌词词典 ([44e81f0](https://github.com/L-1124/QQMusicApi/commit/44e81f0521d73934a3bedacc3ec64870549c5f9c)) by [@L-1124](https://github.com/L-1124)
* **(lyric)** 支持获取多风格翻译歌词 ([43d6429](https://github.com/L-1124/QQMusicApi/commit/43d64299a3e57779859f4ba5f876f0b11198e2ab)) by [@L-1124](https://github.com/L-1124)
* **(lyric)** 支持获取助唱标注歌词及信息 ([3166fea](https://github.com/L-1124/QQMusicApi/commit/3166feabf77e223b82dca6922f4e09dd5eed0a15)) by [@L-1124](https://github.com/L-1124)
* **(search)** 支持彩铃搜索类型 RINGTONE 与彩铃文件类型 RingSongFileType ([6c2118c](https://github.com/L-1124/QQMusicApi/commit/6c2118ccdd6e1e4eed9dd49d82b12bf63664630d)) by [@L-1124](https://github.com/L-1124)
* **(search)** 类型搜索支持选择器 ([e097442](https://github.com/L-1124/QQMusicApi/commit/e097442d2a7e86f7f77bef016416554591370f41)) by [@L-1124](https://github.com/L-1124)
* **(web)** 引入 AuthPolicy.OPTIONAL 并对齐 SDK 凭证策略 ([ea29202](https://github.com/L-1124/QQMusicApi/commit/ea29202766ebc9a309c7fb3db495c246323289f7)) by [@L-1124](https://github.com/L-1124)
* **(web)** 优化枚举参数在 OpenAPI 文档中的说明展示 ([075a1ed](https://github.com/L-1124/QQMusicApi/commit/075a1ed9d964d374b4d34759b7d5f1a3fed937fc)) by [@L-1124](https://github.com/L-1124)
* **(web)** 支持 list[BaseModel] 类型的 JSON Query 参数解析 ([9dd26ee](https://github.com/L-1124/QQMusicApi/commit/9dd26eeff3871c1a4990c58b23d497737e547ed2)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* **(core)** [**breaking**] 重构并统一分页体系 ([cb41e16](https://github.com/L-1124/QQMusicApi/commit/cb41e16e62e9967010663a94db846dd205d45d1b)) by [@L-1124](https://github.com/L-1124) in [#299](https://github.com/L-1124/QQMusicApi/pull/299)
* **(core)** [**breaking**] 移除未使用的 JCE 协议支持 ([dca6c7c](https://github.com/L-1124/QQMusicApi/commit/dca6c7cb623942f02d7cad44b986a8c7fbc91858)) by [@L-1124](https://github.com/L-1124)
* **(lyric)** [**breaking**] 统一 song_id 为 songid ([e6d2a0b](https://github.com/L-1124/QQMusicApi/commit/e6d2a0baae21a3528115635b43a24781b9671017)) by [@L-1124](https://github.com/L-1124)
* **(web)** 引入 Adapter 注册表机制解耦路由声明 ([8b573c6](https://github.com/L-1124/QQMusicApi/commit/8b573c6a4da79e691762ccf9d81390730260b13c)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* **(api)** 补充缺失的 API 模块和数据模型文档映射 ([8fe6095](https://github.com/L-1124/QQMusicApi/commit/8fe6095b154b35406fa2587e585d1f82373720ac)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#299](https://github.com/L-1124/QQMusicApi/pull/299)
* @mirkosalvato1-ctrl
* @github-actions[bot]

## [[0.7.0](https://github.com/L-1124/QQMusicApi/compare/v0.6.9..v0.7.0)] - 2026-07-22

### Bug 修复

* fix retry import path ([75d0693](https://github.com/L-1124/QQMusicApi/commit/75d069344a07c6713b4a616ed6304ca6dc1b740a)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(lyric)** 支持指定特殊歌曲类型(song_type)查询歌词 ([1b0aae0](https://github.com/L-1124/QQMusicApi/commit/1b0aae0db3ee6876b3a77b8d1ce3057b4b3c9cd5)) by [@L-1124](https://github.com/L-1124)
* **(song)** [**breaking**] 重构歌曲查询支持 SongQueryInfo 与 Web POST 批量路由 ([4cbb2c6](https://github.com/L-1124/QQMusicApi/commit/4cbb2c6e993d58db71494ce31809a144bfc33be4)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @github-actions[bot]

## [[0.6.9](https://github.com/L-1124/QQMusicApi/compare/v0.6.8..v0.6.9)] - 2026-07-12

### Bug 修复

* **(web)** 修复凭据刷新异常捕获过宽与 ETag 缓存机制形同虚设的问题 ([305a063](https://github.com/L-1124/QQMusicApi/commit/305a0637f6261b3de3710c504dc8b22ec0ec52b8)) by [@L-1124](https://github.com/L-1124)
* **(web)** 修复配置账号由于重置逻辑缺陷被永久标记失效与流式响应并发槽位泄露 ([56f3034](https://github.com/L-1124/QQMusicApi/commit/56f30347a5182380e14febb1b6b1a80debc74ea3)) by [@L-1124](https://github.com/L-1124)
* **(web)** 避免将 credential 对象盲目混入参数导致 SDK 签名报错 ([fc8b32c](https://github.com/L-1124/QQMusicApi/commit/fc8b32ca1d8d20f16c52f37272798b3688f2848b)) by [@L-1124](https://github.com/L-1124)
* **(web)** 修复 KeyedLock finalizer 泄漏与 Redis 序列化 Pydantic 模型问题 ([5440a5e](https://github.com/L-1124/QQMusicApi/commit/5440a5e83b1d110d29f4e1b2eab74f5a8f509847)) by [@L-1124](https://github.com/L-1124)
* **(web)** 修正 songlist 创建与删除路由的 HTTP 方法 ([43c9ce6](https://github.com/L-1124/QQMusicApi/commit/43c9ce6fd0779895afe70a5c7062d7ead0d69957)) by [@L-1124](https://github.com/L-1124)
* **(web)** 修复凭据刷新锁与限流器的内存泄漏 ([c5ed6a3](https://github.com/L-1124/QQMusicApi/commit/c5ed6a315e7de680b60b63199350fca276781a46)) by [@L-1124](https://github.com/L-1124)
* **(web)** 修复 search 路由声明中 Any 导致的类型检查错误 ([d1aea06](https://github.com/L-1124/QQMusicApi/commit/d1aea0631aeee866cc8b09d1d6a086b07f24e7a9)) by [@L-1124](https://github.com/L-1124)
* **(web)** 修复返回 bool 类型时生成的文档和数据格式问题 ([af8550d](https://github.com/L-1124/QQMusicApi/commit/af8550d08038dc8f66be39e28c9d3a905abf7e63)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(web)** 添加 UserApi 的DisLike和favor api ([b1aa67d](https://github.com/L-1124/QQMusicApi/commit/b1aa67d5e6608d722b337c53274b4d91963a008d)) by [@L-1124](https://github.com/L-1124)
* 新增新碟上架 / MV 分类 / 收藏专辑 / 收藏歌曲接口与推荐新歌地区筛选 ([520c92b](https://github.com/L-1124/QQMusicApi/commit/520c92bd4d3546a20358c0a6daf47f67af8813d8)) by [@jinzhongjia](https://github.com/jinzhongjia) in [#284](https://github.com/L-1124/QQMusicApi/pull/284)

### 功能重构

* **(web)** 收敛配置修改与硬编码路径到配置层 ([0e5950c](https://github.com/L-1124/QQMusicApi/commit/0e5950c9fec28783f081c7d37754de130dcd1950)) by [@L-1124](https://github.com/L-1124)
* **(web)** 抽取统一的 refresh_and_store 方法消除重复，并补全重试刷新失败时的无效标记逻辑 ([a4a0729](https://github.com/L-1124/QQMusicApi/commit/a4a072984f2dce212885bc240640c9a859d9b0ed)) by [@L-1124](https://github.com/L-1124)
* **(web)** 移除 songlist 的动态 getattr 分发以恢复类型安全与修复潜在凭据 KeyError ([c1030e1](https://github.com/L-1124/QQMusicApi/commit/c1030e1d867eed8e42957dbf797f548a754796e5)) by [@L-1124](https://github.com/L-1124)

### 性能优化

* **(web)** 启用 SQLite WAL 模式并延迟反序列化随机凭据 ([7d01994](https://github.com/L-1124/QQMusicApi/commit/7d019942ae3812fe286d90eb668dc52318ccabe7)) by [@L-1124](https://github.com/L-1124)
* **(web)** 缓存路由参数解析以避免重复的 SDK 签名内省 ([61cc5a5](https://github.com/L-1124/QQMusicApi/commit/61cc5a5494afb750149d6689e252cb429e9d109d)) by [@L-1124](https://github.com/L-1124)
* **(web)** 抽取 app 为会话级 fixture 以大幅降低测试耗时 ([6d13b50](https://github.com/L-1124/QQMusicApi/commit/6d13b50ad42c1bf8f56c596a2fd810cadc23208d)) by [@L-1124](https://github.com/L-1124)
* **(web)** 移除缓存层与响应中不必要的双重序列化 ([bbc865c](https://github.com/L-1124/QQMusicApi/commit/bbc865c8aa52da6a027064510e94c8fcf8d5ab76)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @jinzhongjia [#284](https://github.com/L-1124/QQMusicApi/pull/284)
* @github-actions[bot]

## [[0.6.8](https://github.com/L-1124/QQMusicApi/compare/v0.6.7..v0.6.8)] - 2026-07-01

### Bug 修复

* **(web)** 禁用 FastAPI 默认按别名响应，使 JSON 输出与 Python 原生变量名保持一致 ([32459a5](https://github.com/L-1124/QQMusicApi/commit/32459a54c03d8a0a738f1917f9eb19fc6f9ac4ef)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(core)** 新增 SignatureRequiredError 错误码 2000 处理 ([a73313a](https://github.com/L-1124/QQMusicApi/commit/a73313a91549a156358ad9311d0e20d7401b861b)) by [@L-1124](https://github.com/L-1124)
* **(core)** _ensure_session 添加 24h 保活机制 ([2290a32](https://github.com/L-1124/QQMusicApi/commit/2290a32304bcd9052365f60c67f2d4f6b00e4d7e)) by [@L-1124](https://github.com/L-1124)
* **(helper)** 新增辅助功能接口 ([eb0c40c](https://github.com/L-1124/QQMusicApi/commit/eb0c40c1461826955a1eb005afb723438730142a)) by [@L-1124](https://github.com/L-1124)
* **(login)** 支持登出API ([73f2a7e](https://github.com/L-1124/QQMusicApi/commit/73f2a7ee9ad1d48cbec2d6aa9dbf844f44b573c2)) by [@L-1124](https://github.com/L-1124)
* **(lyric)** [**breaking**] 彻底移除 crypt 字段，隐式处理加密状态 ([80edc40](https://github.com/L-1124/QQMusicApi/commit/80edc40e41331f6b5c11146d5daf6eccf344181f)) by [@L-1124](https://github.com/L-1124)
* **(lyric)** [**breaking**] 移除 decrypt 方法，改为默认解密 ([24949c4](https://github.com/L-1124/QQMusicApi/commit/24949c4df8c63b02b35dd69c30e2a8f40d234dfb)) by [@L-1124](https://github.com/L-1124)
* **(song)** 添加特殊歌曲文件类型 TRY_OGG_640 ([fef7e8c](https://github.com/L-1124/QQMusicApi/commit/fef7e8ceb220aa477ea7d8498f8ebfd240f72cc6)) by [@L-1124](https://github.com/L-1124)
* **(user)** 新增收藏/取消收藏歌单 API ([7865434](https://github.com/L-1124/QQMusicApi/commit/7865434782dd205815222fe716f52bac9f84aeec)) by [@jinzhongjia](https://github.com/jinzhongjia) in [#281](https://github.com/L-1124/QQMusicApi/pull/281)
* **(user)** 新增 FeedbackBlack 黑名单 API ([4340554](https://github.com/L-1124/QQMusicApi/commit/4340554aaaafaef175eead7ebced596538bc65e2)) by [@L-1124](https://github.com/L-1124)
* **(web)** 启用 FastAPI 内置 Swagger UI 和 ReDoc，更新文档地址说明 ([a3245ad](https://github.com/L-1124/QQMusicApi/commit/a3245ad3d3863c7f7eec94352d169a32ba4478c6)) by [@L-1124](https://github.com/L-1124)
* **(web)** 重构 Dockerfile 为多阶段构建，修复非 root 用户 uv 缓存权限问题 ([00e16a3](https://github.com/L-1124/QQMusicApi/commit/00e16a37b62e989de37232e8af7e77167a28e823)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* **(core)** 移除 _session_cache 冗余缓存，简化会话验证逻辑 ([0b12b9d](https://github.com/L-1124/QQMusicApi/commit/0b12b9d041a8be24ad84d60bd2ceaed76b81fe92)) by [@L-1124](https://github.com/L-1124)
* **(models)** [**breaking**] 将所有模型中的 alias 统一替换为 validation_alias，隔离序列化字段名 ([c611b91](https://github.com/L-1124/QQMusicApi/commit/c611b91d607d36327662a80d0e126a6958b21bd5)) by [@L-1124](https://github.com/L-1124)
* **(modules)** 移除冗余的 _require_login 调用，统一使用 require_login 参数 ([1a666f4](https://github.com/L-1124/QQMusicApi/commit/1a666f45ae968c235066c07e8b3e82096c3fc668)) by [@L-1124](https://github.com/L-1124)
* **(modules)** 将 _require_login 收敛到 _build_request 的 require_login 参数中 ([d1a92ca](https://github.com/L-1124/QQMusicApi/commit/d1a92ca07d5a98f3f443453e5fc77b8f8c8dc44e)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* **(coding)** 更新需登录接口的编码规范，使用 require_login 参数替代 _require_login ([9e56215](https://github.com/L-1124/QQMusicApi/commit/9e562152ec8039b3045ae6c51006401c93b36a36)) by [@L-1124](https://github.com/L-1124)
* **(dislike)** 更新不喜欢列表项和响应数据的文档说明 ([5dbf711](https://github.com/L-1124/QQMusicApi/commit/5dbf711e46a69f99940f048504446b9e074fd21f)) by [@L-1124](https://github.com/L-1124)
* **(login)** 更新二维码和手机验证码登录状态的文档注释 ([f31d4d0](https://github.com/L-1124/QQMusicApi/commit/f31d4d0132cb61a9935ebea92657fcfa6591926c)) by [@L-1124](https://github.com/L-1124)
* **(readme)** 添加 DeepWiki 相关链接 ([fcea758](https://github.com/L-1124/QQMusicApi/commit/fcea758b80a824cb513a8bdfc8b247da786f5a1e)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @jinzhongjia [#281](https://github.com/L-1124/QQMusicApi/pull/281)
* @github-actions[bot]

## [[0.6.7](https://github.com/L-1124/QQMusicApi/compare/v0.6.6..v0.6.7)] - 2026-06-17

### 功能更新

* **(login)** 新增登录异常子类和错误码映射 ([0ef9645](https://github.com/L-1124/QQMusicApi/commit/0ef9645806c9778cfa6214dd60fa56644568c276)) by [@jinzhongjia](https://github.com/jinzhongjia) in [#269](https://github.com/L-1124/QQMusicApi/pull/269)
* **(qimei)** 增加 24 小时过期重新获取逻辑 ([05aed29](https://github.com/L-1124/QQMusicApi/commit/05aed29096dff31b7d0cbb26ccc66ec50da38bdc)) by [@L-1124](https://github.com/L-1124)
* **(web)** 添加 has_sheet 路由 ([9e7a143](https://github.com/L-1124/QQMusicApi/commit/9e7a1439ff597ae43a4ef99d88ec08ee32889b9a)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* **(coding)** 重写 API 编写指南，补充开发细节 ([9db46de](https://github.com/L-1124/QQMusicApi/commit/9db46def73ec6c2d9826c4a15bc2eb7ba9ed0f37)) by [@L-1124](https://github.com/L-1124)
* 为固定请求平台的 API 补充 docstring 说明 ([aba712e](https://github.com/L-1124/QQMusicApi/commit/aba712e56a7485b4184941480c05f370cd53c548)) by [@L-1124](https://github.com/L-1124)
* 完善快速开始文档并新增多篇核心教程 ([d6143cd](https://github.com/L-1124/QQMusicApi/commit/d6143cdc047ebeb4963b061680a21103ba3d58d4)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#261](https://github.com/L-1124/QQMusicApi/pull/261) [#263](https://github.com/L-1124/QQMusicApi/pull/263) [#264](https://github.com/L-1124/QQMusicApi/pull/264) [#265](https://github.com/L-1124/QQMusicApi/pull/265) [#266](https://github.com/L-1124/QQMusicApi/pull/266) [#268](https://github.com/L-1124/QQMusicApi/pull/268)
* @jinzhongjia [#269](https://github.com/L-1124/QQMusicApi/pull/269)
* @github-actions[bot]
* @renovate[bot]

## [[0.6.6](https://github.com/L-1124/QQMusicApi/compare/v0.6.5..v0.6.6)] - 2026-06-13

### Bug 修复

* **(song)** 修复 get_sheet 获取无曲谱歌曲时触发异常的问题 ([f47a643](https://github.com/L-1124/QQMusicApi/commit/f47a643e956ef52a532b0017ea8365cb2537593d)) by [@L-1124](https://github.com/L-1124)
* **(web)** 修复评论适配器与凭证锁内存泄漏，优化基础设施 ([66a6cc4](https://github.com/L-1124/QQMusicApi/commit/66a6cc4901b1acd99b0c4541f88a1d8e0a9b0888)) by [@L-1124](https://github.com/L-1124)

### Revert

* **(models)** 回退 BaseModel 额外字段处理策略为 extra='ignore' ([f6691e0](https://github.com/L-1124/QQMusicApi/commit/f6691e078b87a45f5178d7a018f9a1bd0d5e391a)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(client)** 支持 zzc 请求签名 ([eb4eb66](https://github.com/L-1124/QQMusicApi/commit/eb4eb66f5c20c2adbe430bbfb11140d0431d48d5)) by [@L-1124](https://github.com/L-1124)
* **(core)** 支持在使用 allow_error_codes 放行时强制解析模型 ([fac2a71](https://github.com/L-1124/QQMusicApi/commit/fac2a71bfb2f2ea700d59215a439fc65b40461f2)) by [@L-1124](https://github.com/L-1124)
* **(core)** 支持通过 override_comm 彻底替代通用请求载荷 ([72edb4f](https://github.com/L-1124/QQMusicApi/commit/72edb4f3cc96a063643f2d58b92d41722ad95e8f)) by [@L-1124](https://github.com/L-1124)
* **(song)** 添加新的曲谱相关 API和相关示例 ([9c461db](https://github.com/L-1124/QQMusicApi/commit/9c461dbdff15acf804ae047a7bc827cd6b1e7dd5)) by [@L-1124](https://github.com/L-1124)
* **(song)** 支持 HasSheetMusic 接口检查歌曲是否有曲谱 ([94723ff](https://github.com/L-1124/QQMusicApi/commit/94723ffda911f74d680f7f661e9436bba74c3612)) by [@L-1124](https://github.com/L-1124)
* **(web)** 补充 requirements.txt ([d806214](https://github.com/L-1124/QQMusicApi/commit/d80621477635f6e0ad3589116cbb97c75e31dc6c)) by [@L-1124](https://github.com/L-1124)

### 性能优化

* **(qrc)** 优化自定义 3DES 解密性能并补充测试 ([0b808a5](https://github.com/L-1124/QQMusicApi/commit/0b808a5537643f2c3bd0ef94e5c72263ec378bb8)) by [@L-1124](https://github.com/L-1124)

### 构建配置

* **(web)** 在 Dockerfile 运行命令中添加 --no-sync 防止容器运行期同步 dev 依赖 ([cf1fbc5](https://github.com/L-1124/QQMusicApi/commit/cf1fbc5523c83b21734d82763a89aef450825674)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @github-actions[bot]

## [[0.6.5](https://github.com/L-1124/QQMusicApi/compare/v0.6.4..v0.6.5)] - 2026-06-12

### Bug 修复

* **(core)** 开启 allow_incoming_cookies=False 防止上下请求的 cookies 污染 ([1cd1b69](https://github.com/L-1124/QQMusicApi/commit/1cd1b69338ffa2f26409480490b18b9c9080a29e)) by [@L-1124](https://github.com/L-1124)
* **(login)** `Platform.WEB` 的 `check_expired` 总是返回 True ([f0b4533](https://github.com/L-1124/QQMusicApi/commit/f0b4533e7c172b6cb5b0556fbd7ff13e8b20f4c7)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @github-actions[bot]

## [[0.6.4](https://github.com/L-1124/QQMusicApi/compare/v0.6.3..v0.6.4)] - 2026-06-12

### Bug 修复

* **(models)** 修复没有 musickey 时误判为 QQ 登录的问题 ([9b122a7](https://github.com/L-1124/QQMusicApi/commit/9b122a77f418d85f1926da889846c61a55bf70a2)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(models)** 修改 BaseModel 的 model_config 设置，允许额外字段 ([12a2334](https://github.com/L-1124/QQMusicApi/commit/12a2334dbde580930b167c728998b6310508597e)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @github-actions[bot]

## [[0.6.3](https://github.com/L-1124/QQMusicApi/compare/v0.6.2..v0.6.3)] - 2026-06-12

### Bug 修复

* **(models)** 修复 jsonpath 通配字段单条解包与收藏 MV subcode 别名不匹配 ([b31f802](https://github.com/L-1124/QQMusicApi/commit/b31f802bad06489315b9b1d3e15f141bcbcde121)) by [@jinzhongjia](https://github.com/jinzhongjia) in [#259](https://github.com/L-1124/QQMusicApi/pull/259)
* **(tests)** 修复 handle_unavailable_api_errors fixture 无法正确捕获测试执行期异常并跳过的问题 ([412d6cf](https://github.com/L-1124/QQMusicApi/commit/412d6cf17d18c97f4fb0ebff9be86f3c86566120)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(user)** get_vip_info 响应模型补充会员身份字段 ([6504373](https://github.com/L-1124/QQMusicApi/commit/650437317290c4905bc81fefed169a9e725f7c29)) by [@jinzhongjia](https://github.com/jinzhongjia) in [#258](https://github.com/L-1124/QQMusicApi/pull/258)

### 功能重构

* **(models)** field_validator → Annotated + BeforeValidator ([5505ed1](https://github.com/L-1124/QQMusicApi/commit/5505ed1fd1630f4e7803a86eb40c7eaf113f8382)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @jinzhongjia [#258](https://github.com/L-1124/QQMusicApi/pull/258) [#259](https://github.com/L-1124/QQMusicApi/pull/259)
* @github-actions[bot]

## [[0.6.2](https://github.com/L-1124/QQMusicApi/compare/v0.6.1..v0.6.2)] - 2026-06-08

### Bug 修复

* **(core)** 将 niquests 网络异常转换为`NetworkError`抛出" ([ff659c5](https://github.com/L-1124/QQMusicApi/commit/ff659c57dae8ad73db74cb00c5ba092b28f36466)) by [@L-1124](https://github.com/L-1124)
* **(core)** 修复 ANDROID 会话初始化的循环依赖和缓存失效问题 ([4f9be43](https://github.com/L-1124/QQMusicApi/commit/4f9be437724497a789265ede40368628858aea47)) by [@L-1124](https://github.com/L-1124)
* **(recommend)** 更新获取猜你喜欢推荐接口，支持传入 Credential, 添加 uid 字段到版本策略 ([81062d0](https://github.com/L-1124/QQMusicApi/commit/81062d0091883abb6904562a4ce5223c295d2b24)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(core)** 添加 getSession 匿名会话初始化和设备 OpenUDID 持久化 ([9a4532e](https://github.com/L-1124/QQMusicApi/commit/9a4532e922d3805ba60bc31b213efddbc4c18702)) by [@L-1124](https://github.com/L-1124)
* **(web)** 补充评论增删路由及推荐认证支持 ([08c9137](https://github.com/L-1124/QQMusicApi/commit/08c9137cb8adcc4ce29c0843f25b4a160819839b)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* **(web)** 重构日志系统 ([20fe8c6](https://github.com/L-1124/QQMusicApi/commit/20fe8c62af0477c5bf1e4afd82f08dcd96881031)) by [@L-1124](https://github.com/L-1124)
* **(web)** 统一代码风格与日志惰性求值 ([4ba0bf0](https://github.com/L-1124/QQMusicApi/commit/4ba0bf06b0e3a88bda6efea699c60ec068b16e91)) by [@L-1124](https://github.com/L-1124)
* **(web)** 补齐路由辅助函数与应用入口类型注解 ([080b2fe](https://github.com/L-1124/QQMusicApi/commit/080b2fe99969f7256005c5a2f23793cacfd6db85)) by [@L-1124](https://github.com/L-1124)
* **(web/routing)** 补齐路由类型与参数校验器类型注解 ([bcedc66](https://github.com/L-1124/QQMusicApi/commit/bcedc66bbb34d768957b36493250e067c4714e74)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @github-actions[bot]

## [[0.6.1](https://github.com/L-1124/QQMusicApi/compare/v0.6.0..v0.6.1)] - 2026-05-20

### Bug 修复

* 传入的platform不生效 ([b19bec5](https://github.com/L-1124/QQMusicApi/commit/b19bec52f044d6508d9506f7111fea6eee5b42de)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(comment)** 支持添加评论和删除评论功能 ([dc5f568](https://github.com/L-1124/QQMusicApi/commit/dc5f5685d31f48b5dd8fc6bfcfdb6fb357884e7e)) by [@L-1124](https://github.com/L-1124)
* **(private-message)** 新增私信接口模块 ([0ce6c77](https://github.com/L-1124/QQMusicApi/commit/0ce6c77b423c01c684cf86ff7a7ee9ca9a70d9fa)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @github-actions[bot]

## [[0.6.0](https://github.com/L-1124/QQMusicApi/compare/v0.5.3..v0.6.0)] - 2026-05-09

### Bug 修复

* **(login)** 修改手机验证码鉴权参数类型为字符串 ([5cfebc6](https://github.com/L-1124/QQMusicApi/commit/5cfebc67cc816e0ca1930f76386fc599215496af)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(client)** 添加连接重试机制参数 ([38134a7](https://github.com/L-1124/QQMusicApi/commit/38134a74cfe9d3b623c46d74136687d9a2731848)) by [@L-1124](https://github.com/L-1124)
* **(core)** [**breaking**] 移除 `RequestGroup`，支持 `Client.gather` 批量并发请求，重构请求速率限制参数 ([632b6a8](https://github.com/L-1124/QQMusicApi/commit/632b6a85fe509bbbab7bbe6e7ae702e34ef49440)) by [@L-1124](https://github.com/L-1124)
* **(web)** 添加 Docker 支持 ([b6f4dfc](https://github.com/L-1124/QQMusicApi/commit/b6f4dfc824c45cdba784904fd937495ab15065cc)) by [@L-1124](https://github.com/L-1124)
* **(web)** 添加 Web 服务路由 ([154d714](https://github.com/L-1124/QQMusicApi/commit/154d714f4bd918ab6b23814f841b154e5b388c94)) by [@L-1124](https://github.com/L-1124) in [#247](https://github.com/L-1124/QQMusicApi/pull/247)
* [**breaking**] 不再支持配置 `Client` 部分参数并且修改并且初始化参数名 ([c4a7001](https://github.com/L-1124/QQMusicApi/commit/c4a7001a007128eba76b89004504b58be60c6f84)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* **(algorithms)** [**breaking**] 移除 Web 端请求签名模块 ([21b3179](https://github.com/L-1124/QQMusicApi/commit/21b31794d89efebbf58505a4310dc95ecd9ba7f0)) by [@L-1124](https://github.com/L-1124)
* **(core)** 重构 API 客户端, 迁移 httpx → niquests ([fc4f1b7](https://github.com/L-1124/QQMusicApi/commit/fc4f1b77f2f001331f38a178a2a16e84279a4549)) by [@L-1124](https://github.com/L-1124)
* **(exception)** [**breaking**] 重构异常体系 ([3f7ef32](https://github.com/L-1124/QQMusicApi/commit/3f7ef3239f90cbcf3bf8ba64ab1561e89683df52)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#247](https://github.com/L-1124/QQMusicApi/pull/247)
* @github-actions[bot]

## [[0.5.3](https://github.com/L-1124/QQMusicApi/compare/v0.5.2..v0.5.3)] - 2026-05-01

### Bug 修复

* **(song)** 传递歌曲链接请求凭证 ([8667e8c](https://github.com/L-1124/QQMusicApi/commit/8667e8c16a071d5b2e96e91e90441db724d71169)) by [@L-1124](https://github.com/L-1124)
* 模型字段类型出现`int | str` ([ed2e450](https://github.com/L-1124/QQMusicApi/commit/ed2e4503fab162ebdabae7368ffd408584f1e91a)) by [@L-1124](https://github.com/L-1124)
* 手机登录没有正常返回验证链接 ([3f69c5d](https://github.com/L-1124/QQMusicApi/commit/3f69c5d3f51353c73ab1c9f5a6637e29dc0aebe4)) by [@L-1124](https://github.com/L-1124)
* [**breaking**] 拼写错误及其他问题 ([6bd129e](https://github.com/L-1124/QQMusicApi/commit/6bd129eed7d9d8bd1b76fbd6389840ee295d6802)) by [@Copilot](https://github.com/Copilot) in [#242](https://github.com/L-1124/QQMusicApi/pull/242)

### 功能更新

* **(api)** 统一分页参数，暴露搜索一致性参数 ([a3d3a5d](https://github.com/L-1124/QQMusicApi/commit/a3d3a5d36b0b1ee85628d4bafde17551ae76e5fe)) by [@L-1124](https://github.com/L-1124)
* **(login)** 细化登录异常体系并修正请求参数 ([fb9d2e6](https://github.com/L-1124/QQMusicApi/commit/fb9d2e6ed180b7188cc059b3a98ce67ec4760c0d)) by [@L-1124](https://github.com/L-1124) in [#245](https://github.com/L-1124/QQMusicApi/pull/245)

### 贡献者

* @L-1124 [#245](https://github.com/L-1124/QQMusicApi/pull/245)
* @Copilot [#242](https://github.com/L-1124/QQMusicApi/pull/242)
* @github-actions[bot]

## [[0.5.2](https://github.com/L-1124/QQMusicApi/compare/v0.5.1..v0.5.2)] - 2026-04-18

### Bug 修复

* `UserFavSonglistResponse`jsonpath错误 ([2c54ebb](https://github.com/L-1124/QQMusicApi/commit/2c54ebb8d21a8ba02bb5b865a7ff0aa9aadcbc0d)) by [@L-1124](https://github.com/L-1124)
* `GetAlbumSongResponse`上游返回单个歌曲信息报错 ([adbdc40](https://github.com/L-1124/QQMusicApi/commit/adbdc4069f964125ca2228d36014f64893f3e69a)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(core)** 为 ResponsePager 添加 next 与 has_more ([0a63a26](https://github.com/L-1124/QQMusicApi/commit/0a63a264433bf37b5854064aa8ef95edba97adab)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* **(pagination)** 修正分页示例错误 ([c310450](https://github.com/L-1124/QQMusicApi/commit/c31045021034ce130136a17b458091c456998d53)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @renovate[bot] [#240](https://github.com/L-1124/QQMusicApi/pull/240)
* @github-actions[bot]

## [[0.5.1](https://github.com/L-1124/QQMusicApi/compare/v0.5.0..v0.5.1)] - 2026-04-13

### 功能更新

* 获取歌曲文件支持传入歌曲类型 ([a2ad367](https://github.com/L-1124/QQMusicApi/commit/a2ad3675ac56a501f8e08e761e12c68bf6155a98)) by [@L-1124](https://github.com/L-1124)
* [**breaking**] 重构歌曲文件获取逻辑，支持获取特殊类型的歌曲文件 ([5e31a48](https://github.com/L-1124/QQMusicApi/commit/5e31a4888cf3d4818b3cd59861ffc4d883c4ca1a)) by [@L-1124](https://github.com/L-1124)
* 接口请求支持更方便的下一页、换一批请求 ([98693f8](https://github.com/L-1124/QQMusicApi/commit/98693f86995df7a62ca705a46643afffb3306e4a)) by [@L-1124](https://github.com/L-1124) in [#235](https://github.com/L-1124/QQMusicApi/pull/235)

### 功能重构

* **(login)** 优化 MQTT 登录链路并替换 HTTP 重试实现 ([244e000](https://github.com/L-1124/QQMusicApi/commit/244e000c08dce6beb3ab46c7d266c361515b4b20)) by [@L-1124](https://github.com/L-1124) in [#237](https://github.com/L-1124/QQMusicApi/pull/237)

### 文档更新

* **(index)** 修正首页使用示例 ([ebafd9c](https://github.com/L-1124/QQMusicApi/commit/ebafd9cfc119c35e8b7a8fa16cd60abe81657707)) by [@L-1124](https://github.com/L-1124)
* 添加缺少的模块文档 ([376970e](https://github.com/L-1124/QQMusicApi/commit/376970ececc30e876342548ddacded06e48112d7)) by [@L-1124](https://github.com/L-1124)
* 更新 index.md ([d8e3668](https://github.com/L-1124/QQMusicApi/commit/d8e3668fdfb8e4766f8cf0cbc0e3bb9eece0bfd0)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#235](https://github.com/L-1124/QQMusicApi/pull/235) [#237](https://github.com/L-1124/QQMusicApi/pull/237)
* @renovate[bot] [#221](https://github.com/L-1124/QQMusicApi/pull/221) [#231](https://github.com/L-1124/QQMusicApi/pull/231) [#232](https://github.com/L-1124/QQMusicApi/pull/232) [#236](https://github.com/L-1124/QQMusicApi/pull/236) [#238](https://github.com/L-1124/QQMusicApi/pull/238)
* @github-actions[bot]

## [[0.5.0](https://github.com/L-1124/QQMusicApi/compare/v0.4.1..v0.5.0)] - 2026-04-02

### Bug 修复

* **(LoginApi)** 限制手机验证码登录仅支持手机客户端 ([678694d](https://github.com/L-1124/QQMusicApi/commit/678694d4603fea0bd670b169be79c5eebbf64d98)) by [@L-1124](https://github.com/L-1124)
* **(api)** 修正登录与歌手接口平台契约 ([3f7f797](https://github.com/L-1124/QQMusicApi/commit/3f7f797bc09a4b32ea95409b6d13aab25b203758)) by [@L-1124](https://github.com/L-1124)
* **(client)** 修改请求参数构建错误 ([d28fe0e](https://github.com/L-1124/QQMusicApi/commit/d28fe0ec3a8551f5cccdeebeeabb2ab341613ef5)) by [@L-1124](https://github.com/L-1124)
* **(client)** 模块属性在同一实例内未能复用 ([2250227](https://github.com/L-1124/QQMusicApi/commit/2250227426a3d02e6af8d91ec4798ce34d7f7dc2)) by [@L-1124](https://github.com/L-1124)
* **(examples)** 修正下载示例的 CDN 访问 ([c24bd00](https://github.com/L-1124/QQMusicApi/commit/c24bd00bf9fd243d3583310e922eb85e07d4f5e5)) by [@L-1124](https://github.com/L-1124)
* **(login)** 更正刷新凭证方法命名 ([a81b738](https://github.com/L-1124/QQMusicApi/commit/a81b73812e17158b75cf61202ea43b71098ff6ee)) by [@L-1124](https://github.com/L-1124)
* **(login)** 明确二维码登录事件流与网络异常行为 ([0a348e4](https://github.com/L-1124/QQMusicApi/commit/0a348e48b17ac37cb9526d56026fcc3a40e8b919)) by [@L-1124](https://github.com/L-1124)
* **(mqtt)** 明确断链回调与调试日志语义 ([3e07727](https://github.com/L-1124/QQMusicApi/commit/3e07727586678710a00e31372878881b12a91491)) by [@L-1124](https://github.com/L-1124)
* **(song)** 修正 DTS_X 文件类型定义 ([992fe38](https://github.com/L-1124/QQMusicApi/commit/992fe3815a42cc0312d101f957790508f5dd3396)) by [@L-1124](https://github.com/L-1124)
* **(songlist)** 修正歌单写接口请求参数 ([004feb2](https://github.com/L-1124/QQMusicApi/commit/004feb25a72ac3a8a83eee9de54ba611f6c4f125)) by [@L-1124](https://github.com/L-1124)
* **(top)** 修复排行榜标签参数布尔透传 ([afff4fc](https://github.com/L-1124/QQMusicApi/commit/afff4fcf3303d1c07f1c2ca125a44b23ac2ee1c7)) by [@L-1124](https://github.com/L-1124)
* 更新登录模块以支持平台判断，修复二维码获取错误 ([bc1bdfa](https://github.com/L-1124/QQMusicApi/commit/bc1bdfa4bb8b67b48d952912c6bd0d1695425fba)) by [@L-1124](https://github.com/L-1124)
* 修复版本配置不对 ([9d71428](https://github.com/L-1124/QQMusicApi/commit/9d71428e3637cd19f410cb81c54f5fac57019392)) by [@L-1124](https://github.com/L-1124)
* resolve TypeError with Generic TypedDict on Python < 3.11 ([f142965](https://github.com/L-1124/QQMusicApi/commit/f14296511ca453bf20e196d44e1eb0a6e14ba12a)) by [@L-1124](https://github.com/L-1124)

### Config

* **(hooks)** 从 pre-commit 迁移到 prek ([2821122](https://github.com/L-1124/QQMusicApi/commit/2821122e668264e9e7f3d879e8cae536ac08d580)) by [@L-1124](https://github.com/L-1124)

### Revert

* **(core)** 重命名限流异常 ([271bc3b](https://github.com/L-1124/QQMusicApi/commit/271bc3b3f38fcc35d5e29dcd2d1553e5ee0cd8d5)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(Song)** 支持 dts:x 音质获取 ([5d8011a](https://github.com/L-1124/QQMusicApi/commit/5d8011a3a354a2f16415a2f322da23b717e26434)) by [@L-1124](https://github.com/L-1124)
* **(album)** 补充专辑响应模型 ([17cf26d](https://github.com/L-1124/QQMusicApi/commit/17cf26ded4e538278d787fa6c521bde05496b2db)) by [@L-1124](https://github.com/L-1124)
* **(api)** 添加 CDN 调度相关响应模型 ([56584ef](https://github.com/L-1124/QQMusicApi/commit/56584ef5be62f86edd130e2cc13fe8373b98eceb)) by [@L-1124](https://github.com/L-1124)
* **(client)** 添加自动重试能力 ([a46c02b](https://github.com/L-1124/QQMusicApi/commit/a46c02b112adff8c919cc653d408ccc261324b89)) by [@L-1124](https://github.com/L-1124)
* **(comment)** 补充评论响应模型 ([9781045](https://github.com/L-1124/QQMusicApi/commit/9781045b466c143b61bdd53e8ddcf3fd2ddd6a52)) by [@L-1124](https://github.com/L-1124)
* **(credential)** 支持凭证过期判断并完善文档 ([754752f](https://github.com/L-1124/QQMusicApi/commit/754752fbbdd09895ae460e123ddc87cc462d84cc)) by [@L-1124](https://github.com/L-1124)
* **(login)** 完善刷新参数与过期错误识别 ([5049b4e](https://github.com/L-1124/QQMusicApi/commit/5049b4e61227c8c10132de649725d075d5e2a62c)) by [@L-1124](https://github.com/L-1124)
* **(login)** 引入登录会话对象 ([84922ea](https://github.com/L-1124/QQMusicApi/commit/84922eaba08a34ff859eddd5765fd568ed1e2e5d)) by [@L-1124](https://github.com/L-1124)
* **(lyric)** 补充歌词响应模型 ([946184b](https://github.com/L-1124/QQMusicApi/commit/946184b4ba48735e50c614c12a78e735dd9cfaa9)) by [@L-1124](https://github.com/L-1124)
* **(models)** 完善封面链接获取 ([ded12d6](https://github.com/L-1124/QQMusicApi/commit/ded12d6cebcd09a52db136c55a3f7bc0336ec60e)) by [@L-1124](https://github.com/L-1124)
* **(models)** 补充推荐响应模型 ([18c1935](https://github.com/L-1124/QQMusicApi/commit/18c19357b3b327610bc122410a77804fd398c5df)) by [@L-1124](https://github.com/L-1124)
* **(models)** 新增通用响应基类并支持 JSONPath 字段提取 ([36084c6](https://github.com/L-1124/QQMusicApi/commit/36084c6443f90f71028d651d71ede0b15f8fe45a)) by [@L-1124](https://github.com/L-1124)
* **(mv)** 新增 MV 响应模型并接入类型化解析 ([8c690e3](https://github.com/L-1124/QQMusicApi/commit/8c690e339959f08483b99943049bcfc5f6015c74)) by [@L-1124](https://github.com/L-1124)
* **(search)** 新增搜索响应模型并接入类型化解析 ([ffa12ca](https://github.com/L-1124/QQMusicApi/commit/ffa12cad0963b61ea8723827e6653e2af116f935)) by [@L-1124](https://github.com/L-1124)
* **(singer)** 补充歌手响应模型 ([c3697ad](https://github.com/L-1124/QQMusicApi/commit/c3697ad1682c6813bff2059e6b0972b7ffbbabfb)) by [@L-1124](https://github.com/L-1124)
* **(song)** 补充歌曲接口模型 ([828268d](https://github.com/L-1124/QQMusicApi/commit/828268db92190432ed88f0db9231cae37095c59e)) by [@L-1124](https://github.com/L-1124)
* **(song)** 新增多音质支持（7.1全景声/杜比全景声/NAC/黑胶） ([f7296fc](https://github.com/L-1124/QQMusicApi/commit/f7296fc26675d2cbdb5e94340fce5d4f53374921)) by [@L-1124](https://github.com/L-1124)
* **(songlist)** 补充歌单响应模型 ([c289c88](https://github.com/L-1124/QQMusicApi/commit/c289c889afe2f0d0a0a852c86b9b3777ff6f253a)) by [@L-1124](https://github.com/L-1124)
* **(top)** 补充排行榜响应模型 ([4175d5b](https://github.com/L-1124/QQMusicApi/commit/4175d5be573e7d6628c61503840a0340955e25e9)) by [@L-1124](https://github.com/L-1124)
* **(user)** 补充用户响应模型 ([e1f1b8c](https://github.com/L-1124/QQMusicApi/commit/e1f1b8cf3a94ae2801aad6b2bbee9538fc36241d)) by [@L-1124](https://github.com/L-1124)
* **(user)** 自动为主页和会员接口补占位凭证 ([ab53d36](https://github.com/L-1124/QQMusicApi/commit/ab53d36e0ebbcf1268fbb2a9f71fa164fc2f64f8)) by [@L-1124](https://github.com/L-1124)
* **(user)** 移除 get_euin 和 get_musicid 接口 ([4975fdf](https://github.com/L-1124/QQMusicApi/commit/4975fdf292a4e86f3668df286e7208ec5876a075)) by [@L-1124](https://github.com/L-1124)
* 自定义qimei获取时设备文件缓存路径 ([4a7bc21](https://github.com/L-1124/QQMusicApi/commit/4a7bc21546c00fbddb85ddf9354f9338ab6290e8)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* **(api)** 统一请求架构并重构模块与批处理模型 ([7099103](https://github.com/L-1124/QQMusicApi/commit/7099103d92587de2c7d7c1a17be48587b1f9b53d)) by [@L-1124](https://github.com/L-1124) in [#226](https://github.com/L-1124/QQMusicApi/pull/226)
* **(core)** 将 RateLimitError 重命名为 GlobalAuthFailedError ([b6b90c5](https://github.com/L-1124/QQMusicApi/commit/b6b90c561db42ba835f540616544bf9bfc7573e7)) by [@L-1124](https://github.com/L-1124)
* **(core)** 收敛核心层数据校验与辅助逻辑 ([2b7cc32](https://github.com/L-1124/QQMusicApi/commit/2b7cc32c8c441322a77e8fb96b5237282b98955a)) by [@L-1124](https://github.com/L-1124)
* **(core)** 收敛核心层异常与平台语义 ([57de232](https://github.com/L-1124/QQMusicApi/commit/57de232b14c03f47c5960db144dd02a2bc1b8271)) by [@L-1124](https://github.com/L-1124)
* **(login)** 重构登录流程模块职责 ([969b94c](https://github.com/L-1124/QQMusicApi/commit/969b94ce402ddfea3c48227d3a91984389e9e235)) by [@L-1124](https://github.com/L-1124)
* **(models)** 按测试回退响应模型默认值 ([8edca85](https://github.com/L-1124/QQMusicApi/commit/8edca85df834b83e7bb2b7c2826f56a8c37c68c4)) by [@L-1124](https://github.com/L-1124)
* **(models)** 统一基础模型别名映射 ([d34a7e7](https://github.com/L-1124/QQMusicApi/commit/d34a7e736fd71c529c7efc098276aba82737886c)) by [@L-1124](https://github.com/L-1124)
* **(mqtt)** 使用 paho-mqtt 重构客户端实现 ([644ecee](https://github.com/L-1124/QQMusicApi/commit/644ecee3c15a05d2b1f6c0a01c49635936bcbc72)) by [@L-1124](https://github.com/L-1124)
* **(search)** 统一搜索类型枚举 ([37fddf8](https://github.com/L-1124/QQMusicApi/commit/37fddf8178e33e7704159dd915acd93a0410780b)) by [@L-1124](https://github.com/L-1124)
* **(song)** 调整歌曲取链参数支持 ([d7d4ab6](https://github.com/L-1124/QQMusicApi/commit/d7d4ab69f55395372dd0fd5e5f52f435dd55215e)) by [@L-1124](https://github.com/L-1124)
* **(song)** 去除歌曲链接分组与自动拼接并调整示例 ([04624fd](https://github.com/L-1124/QQMusicApi/commit/04624fd7bee01446b6094f0f4267c04c6a82daff)) by [@L-1124](https://github.com/L-1124)
* **(tests)** 重构测试文件 ([62fac87](https://github.com/L-1124/QQMusicApi/commit/62fac873ccc33507182eb54fb537363eb979234f)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* **(license)** 切换 GPL 协议说明 ([45c74ad](https://github.com/L-1124/QQMusicApi/commit/45c74ad7be35b685dee3601a8ae4eb0c6bbed85c)) by [@L-1124](https://github.com/L-1124)
* **(models)** 完善模型注释 ([c893f9d](https://github.com/L-1124/QQMusicApi/commit/c893f9d09e82f17385c0f3048ac26f4c0d531c0d)) by [@L-1124](https://github.com/L-1124)
* 更新文档配置文件说明 ([d42966a](https://github.com/L-1124/QQMusicApi/commit/d42966a265f15a74eb0348eda35734cf84a5911a)) by [@L-1124](https://github.com/L-1124)
* 更新文档 ([9a13de2](https://github.com/L-1124/QQMusicApi/commit/9a13de2b6aae6c6df8abe3e4879aed819f06d278)) by [@L-1124](https://github.com/L-1124)
* 更新 README.md.修正图像链接，优化格式和内容，增强可读性 ([7a42d6f](https://github.com/L-1124/QQMusicApi/commit/7a42d6f66ef756ba737dbf6eb672b7293bf06996)) by [@L-1124](https://github.com/L-1124)
* 添加评论 API 文档并更新用户 API 文档注释 ([618bf5a](https://github.com/L-1124/QQMusicApi/commit/618bf5a482eb81bba49883c39afbbae4ea3b3077)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#226](https://github.com/L-1124/QQMusicApi/pull/226)
* @github-actions[bot]

## [[0.4.1](https://github.com/L-1124/QQMusicApi/compare/v0.4.0..v0.4.1)] - 2025-12-28

### 文档更新

* 更新文档和代码注释 ([62d41ee](https://github.com/L-1124/QQMusicApi/commit/62d41eecbfc00541f4910955625c6c1ee14cc13a)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @github-actions[bot]
* @L-1124

## [[0.4.0](https://github.com/L-1124/QQMusicApi/compare/v0.3.6..v0.4.0)] - 2025-12-27

### Bug 修复

* 优先从 purl 获取歌曲链接并更新 ct 参数 ([3ccc5da](https://github.com/L-1124/QQMusicApi/commit/3ccc5daaf0b3d35a4b7375824b213c07687fa992)) by [@jinzhongjia](https://github.com/jinzhongjia) in [#219](https://github.com/L-1124/QQMusicApi/pull/219)

### 功能更新

* 添加获取时刻评论的功能并且修改API返回为原始数据 ([3c7f6ef](https://github.com/L-1124/QQMusicApi/commit/3c7f6eff438a0c403d36b87e3559e7a5416425fb)) by [@L-1124](https://github.com/L-1124)
* 删除API缓存功能 ([36b04f7](https://github.com/L-1124/QQMusicApi/commit/36b04f785b6202bd6e95b26da3d9971e2ecc6bbf)) by [@L-1124](https://github.com/L-1124)
* 支持QQ音乐APP扫码登录 ([9f8c855](https://github.com/L-1124/QQMusicApi/commit/9f8c855210c23fa38885d4d150419ec551bb6d03)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* 移除 API 请求中的 exclude_params 参数 ([59694d3](https://github.com/L-1124/QQMusicApi/commit/59694d39d2064e5a08d0eccf7a1efbcc300cb919)) by [@L-1124](https://github.com/L-1124)
* 优化 ApiRequest Cookies 管理 ([34a5876](https://github.com/L-1124/QQMusicApi/commit/34a5876fc54120fc049469b845ace4da94459413)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* Update README links and image sources ([7c09d07](https://github.com/L-1124/QQMusicApi/commit/7c09d07468e6b35802d558c73e81f490a99533bc)) by [@L-1124](https://github.com/L-1124)
* 更新 README.md ([ebf3347](https://github.com/L-1124/QQMusicApi/commit/ebf33472e0ff1e532b378fa353bf9ce51caf2d0a)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @github-actions[bot]
* @L-1124 [#218](https://github.com/L-1124/QQMusicApi/pull/218)
* @jinzhongjia [#217](https://github.com/L-1124/QQMusicApi/pull/217) [#219](https://github.com/L-1124/QQMusicApi/pull/219)
* @renovate[bot] [#190](https://github.com/L-1124/QQMusicApi/pull/190)

## [[0.3.6](https://github.com/L-1124/QQMusicApi/compare/v0.3.5..v0.3.6)] - 2025-08-22

### Bug 修复

* **(comment)** 获取歌曲热评时页码错误 ([b8d2d3d](https://github.com/L-1124/QQMusicApi/commit/b8d2d3dfc117b74d0d209b697288dafe1f98d360)) by [@L-1124](https://github.com/L-1124)
* 错误地将歌曲链接缓存 ([eec0100](https://github.com/L-1124/QQMusicApi/commit/eec01001e24d7fa8135b40296b300657a75e5c17)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(comment)** 获取推荐评论 ([f4b1eda](https://github.com/L-1124/QQMusicApi/commit/f4b1eda6bd971bfe08351d83c2964d035b7a8551)) by [@L-1124](https://github.com/L-1124)
* **(comment)** 获取歌曲最新评论 ([1ae5875](https://github.com/L-1124/QQMusicApi/commit/1ae58759d771d9fbfd7e4431cf55525a58cf0463)) by [@L-1124](https://github.com/L-1124)
* 获取歌曲评论数量 ([f484e7f](https://github.com/L-1124/QQMusicApi/commit/f484e7f9dc8c2911fe404f843161e717aa615184)) by [@L-1124](https://github.com/L-1124)
* 获取雷达推荐歌曲 ([04b5923](https://github.com/L-1124/QQMusicApi/commit/04b59238b2d9a5af3533844b178a990b0a1b550e)) by [@L-1124](https://github.com/L-1124)
* 支持获取推荐歌单，推荐新歌 ([460be11](https://github.com/L-1124/QQMusicApi/commit/460be1125af242c409ff91d06038b25f305702fd)) by [@L-1124](https://github.com/L-1124)
* 升级加密算法 ([2f01428](https://github.com/L-1124/QQMusicApi/commit/2f01428c3b23ec29691100c9417bba205ae04f83)) by [@L-1124](https://github.com/L-1124)
* 支持主页推荐，猜你喜欢获取 ([64469cc](https://github.com/L-1124/QQMusicApi/commit/64469ccfaa1404b7e43a66e3ad3927908df35f11)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* **(contributing)** 更新贡献文档 ([e834b32](https://github.com/L-1124/QQMusicApi/commit/e834b325215be02caef1883e767a03b95aeeca6b)) by [@L-1124](https://github.com/L-1124)
* 修改文档错误 ([a01cf0f](https://github.com/L-1124/QQMusicApi/commit/a01cf0f36c0edaf610d1b435c154c1f33b4493d8)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @github-actions[bot]
* @L-1124
* @renovate[bot] [#169](https://github.com/L-1124/QQMusicApi/pull/169) [#174](https://github.com/L-1124/QQMusicApi/pull/174) [#184](https://github.com/L-1124/QQMusicApi/pull/184) [#185](https://github.com/L-1124/QQMusicApi/pull/185) [#186](https://github.com/L-1124/QQMusicApi/pull/186) [#187](https://github.com/L-1124/QQMusicApi/pull/187) [#188](https://github.com/L-1124/QQMusicApi/pull/188) [#189](https://github.com/L-1124/QQMusicApi/pull/189)

## [[0.3.5](https://github.com/L-1124/QQMusicApi/compare/v0.3.4..v0.3.5)] - 2025-07-29

### Bug 修复

* **(login)** “限制设备数量”导致无法登录时无任何提示 ([faeca45](https://github.com/L-1124/QQMusicApi/commit/faeca45381bd3bcc1efbc8d92fbfc86bdfda9baa)) by [@L-1124](https://github.com/L-1124)
* 修复请求可变参数错误 ([0b3dea8](https://github.com/L-1124/QQMusicApi/commit/0b3dea8288a3d7236ef04560896c465d3bc6efda)) by [@L-1124](https://github.com/L-1124)
* update qq qrlogin module/method ([f24adb8](https://github.com/L-1124/QQMusicApi/commit/f24adb8adecb0e476c9ca25f72b8516bf616133a)) by [@aynakeya](https://github.com/aynakeya) in [#178](https://github.com/L-1124/QQMusicApi/pull/178)
* 'RequestGroup' 返回数据序号错误 ([17fbd53](https://github.com/L-1124/QQMusicApi/commit/17fbd53cce7bc34cc071080d02ed8cad2bd7d1a3)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* 添加获取精彩评论（歌曲热评）的能力 ([99947c8](https://github.com/L-1124/QQMusicApi/commit/99947c84bbd42eb5d5100567dd59ec7c6ea6bfdc)) by [@Aas-ee](https://github.com/Aas-ee) in [#161](https://github.com/L-1124/QQMusicApi/pull/161)

### 文档更新

* **(comment)** 增加歌曲热评返回参数注释 ([418b032](https://github.com/L-1124/QQMusicApi/commit/418b0324d7638f28a69e74b0318c1f2f43d8496c)) by [@Aas-ee](https://github.com/Aas-ee) in [#164](https://github.com/L-1124/QQMusicApi/pull/164)

### 贡献者

* @github-actions[bot]
* @L-1124
* @renovate[bot] [#152](https://github.com/L-1124/QQMusicApi/pull/152) [#153](https://github.com/L-1124/QQMusicApi/pull/153) [#154](https://github.com/L-1124/QQMusicApi/pull/154) [#155](https://github.com/L-1124/QQMusicApi/pull/155) [#156](https://github.com/L-1124/QQMusicApi/pull/156) [#157](https://github.com/L-1124/QQMusicApi/pull/157) [#158](https://github.com/L-1124/QQMusicApi/pull/158) [#159](https://github.com/L-1124/QQMusicApi/pull/159) [#166](https://github.com/L-1124/QQMusicApi/pull/166) [#167](https://github.com/L-1124/QQMusicApi/pull/167) [#168](https://github.com/L-1124/QQMusicApi/pull/168) [#170](https://github.com/L-1124/QQMusicApi/pull/170) [#171](https://github.com/L-1124/QQMusicApi/pull/171)
* @aynakeya [#178](https://github.com/L-1124/QQMusicApi/pull/178)
* @Aas-ee [#161](https://github.com/L-1124/QQMusicApi/pull/161) [#164](https://github.com/L-1124/QQMusicApi/pull/164)

## [[0.3.4](https://github.com/L-1124/QQMusicApi/compare/v0.3.3..v0.3.4)] - 2025-03-20

### Bug 修复

* `is_expired` 和 `can_refresh` 判断错误 ([a28a473](https://github.com/L-1124/QQMusicApi/commit/a28a47371380942d45c8b565acb38083e45ac8f0)) by [@L-1124](https://github.com/L-1124)
* modify fields to filter of `get_friend` ([660ca49](https://github.com/L-1124/QQMusicApi/commit/660ca4991afac86afabfb45ce966a50e5416f7b9)) by [@aurora0x27](https://github.com/aurora0x27) in [#151](https://github.com/L-1124/QQMusicApi/pull/151)
* `credential` 未强制为关键字参数 ([147ab2d](https://github.com/L-1124/QQMusicApi/commit/147ab2d118e3aa3aaa2c99fa0ce48ddddb166527)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* 重构 Web Port Parser ([1cfb62d](https://github.com/L-1124/QQMusicApi/commit/1cfb62d502a79bd3dfaeb1de44a7d9192eb4911d)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* Web Port 文档 ([ffc8842](https://github.com/L-1124/QQMusicApi/commit/ffc884230ab7c12b6d392923474394ca7b0aa9de)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @github-actions[bot]
* @L-1124
* @aurora0x27 [#151](https://github.com/L-1124/QQMusicApi/pull/151)
* @renovate[bot] [#142](https://github.com/L-1124/QQMusicApi/pull/142) [#145](https://github.com/L-1124/QQMusicApi/pull/145)

## [[0.3.3](https://github.com/L-1124/QQMusicApi/compare/v0.3.2..v0.3.3)] - 2025-03-15

### Bug 修复

* **(songlist)** 第一次获取最大歌曲量 ([a3bc27e](https://github.com/L-1124/QQMusicApi/commit/a3bc27ebf4be16868f9047639ea94c01dc0bbcd8)) by [@liuhangbin](https://github.com/liuhangbin) in [#147](https://github.com/L-1124/QQMusicApi/pull/147)
* 修复设置全局Session未生效 ([73e8cba](https://github.com/L-1124/QQMusicApi/commit/73e8cba4b466ab6ee4550264f32149cecd99e692)) by [@L-1124](https://github.com/L-1124)
* 部分API使用缓存 ([cd58f01](https://github.com/L-1124/QQMusicApi/commit/cd58f01a605a6599de6d88b08d073b6d21b29b72)) by [@L-1124](https://github.com/L-1124)
* 修复`get_singer_list_index`返回为空报错 ([f9993a9](https://github.com/L-1124/QQMusicApi/commit/f9993a908f2dd1a56acbd6fce926049aa9a99b3b)) by [@L-1124](https://github.com/L-1124)
* Docker 运行出错 ([47295db](https://github.com/L-1124/QQMusicApi/commit/47295db3b1fd03b23c29ae750fc71c2ddf3e575b)) by [@L-1124](https://github.com/L-1124)
* 修复qimei请求失败 ([0a781dd](https://github.com/L-1124/QQMusicApi/commit/0a781dd8b6b76d6abc4bbd6fc6709676a525c667)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(Songlist)** 添加歌单处理函数 ([49eeafd](https://github.com/L-1124/QQMusicApi/commit/49eeafdfff58451a010b949f61d7af0e8d72afd8)) by [@liuhangbin](https://github.com/liuhangbin) in [#144](https://github.com/L-1124/QQMusicApi/pull/144)
* 添加日志记录功能以跟踪Session的创建、设置和清除 ([d89e046](https://github.com/L-1124/QQMusicApi/commit/d89e046520def6586dfef4aa93f2c39d7c32865e)) by [@L-1124](https://github.com/L-1124)
* 优化返回注释 ([0f5da78](https://github.com/L-1124/QQMusicApi/commit/0f5da78aad5221fce49b249e988d2740b861e17c)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* 更新 README.md ([ef6c07c](https://github.com/L-1124/QQMusicApi/commit/ef6c07c57b667fa1681df7ac0851a95863d1d372)) by [@L-1124](https://github.com/L-1124)
* 修改 changelog 生成规则 ([da3e829](https://github.com/L-1124/QQMusicApi/commit/da3e829f5d1934ceb09bf6c97c84250f6bede07e)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @github-actions[bot]
* @L-1124
* @liuhangbin [#144](https://github.com/L-1124/QQMusicApi/pull/144) [#147](https://github.com/L-1124/QQMusicApi/pull/147)

## [[0.3.2](https://github.com/L-1124/QQMusicApi/compare/v0.3.1..v0.3.2)] - 2025-03-02

### Bug 修复

* comm 参数未合并 ([d8cac55](https://github.com/L-1124/QQMusicApi/commit/d8cac55c1d1a27d0f08ed9027139265cd97e8626)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @github-actions[bot]
* @L-1124

## [[0.3.1](https://github.com/L-1124/QQMusicApi/compare/v0.3.0..v0.3.1)] - 2025-03-02

### Bug 修复

* Cookies 导入为 Credential 时错误 ([30e40e3](https://github.com/L-1124/QQMusicApi/commit/30e40e3ece7ea61117d59bdef73d857451f5e495)) by [@L-1124](https://github.com/L-1124)
* `RequsetGroup` 请求数量过多报错 ([ff2c65b](https://github.com/L-1124/QQMusicApi/commit/ff2c65b3b5d40d4d208b9d03edd38b580fc3ec7a)) by [@L-1124](https://github.com/L-1124)
* RequestGroup 解析数据错误 ([257f28f](https://github.com/L-1124/QQMusicApi/commit/257f28f2a6c3b8b5353d04aad3b3c28b1b16b9f9)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(singer)** 添加获取全部歌曲，专辑，MV调用 ([fe48011](https://github.com/L-1124/QQMusicApi/commit/fe4801156d3938b84ada827a1e253b00cc9555d9)) by [@liuhangbin](https://github.com/liuhangbin) in [#140](https://github.com/L-1124/QQMusicApi/pull/140)
* 默认开启 Http2 ([b6ea59e](https://github.com/L-1124/QQMusicApi/commit/b6ea59ec71ce669fe6f47e7c45017d0d0eb13d4d)) by [@L-1124](https://github.com/L-1124)
* 手动清除API缓存 ([4ad301f](https://github.com/L-1124/QQMusicApi/commit/4ad301f5e4f6d079cc15b87e84fdc58161461f51)) by [@L-1124](https://github.com/L-1124)
* 优先通过 Credential 字段判断是否过期 ([e6dd11d](https://github.com/L-1124/QQMusicApi/commit/e6dd11d5200950b51feb73b855edd5942251fdb8)) by [@L-1124](https://github.com/L-1124)
* 使用 OrJson 加快 json 解析 ([fe1c430](https://github.com/L-1124/QQMusicApi/commit/fe1c430cf6b3423a83a980800e211893bd17030e)) by [@L-1124](https://github.com/L-1124)

### 性能优化

* **(singer)** 优化请求性能 ([4245dd9](https://github.com/L-1124/QQMusicApi/commit/4245dd928843b0e89c6c7b15e4b399376eeb59f2)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* 补充代理配置 ([9977ec9](https://github.com/L-1124/QQMusicApi/commit/9977ec960418e108880cbdbe54dd6cebc25df36b)) by [@L-1124](https://github.com/L-1124)
* 更新文档 ([c4312ae](https://github.com/L-1124/QQMusicApi/commit/c4312ae1a8d0045442fb8e91bd9d0109429e59e1)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @github-actions[bot]
* @renovate[bot] [#121](https://github.com/L-1124/QQMusicApi/pull/121) [#122](https://github.com/L-1124/QQMusicApi/pull/122) [#123](https://github.com/L-1124/QQMusicApi/pull/123) [#132](https://github.com/L-1124/QQMusicApi/pull/132) [#137](https://github.com/L-1124/QQMusicApi/pull/137) [#138](https://github.com/L-1124/QQMusicApi/pull/138) [#139](https://github.com/L-1124/QQMusicApi/pull/139)
* @liuhangbin [#140](https://github.com/L-1124/QQMusicApi/pull/140)

## [[0.3.0](https://github.com/L-1124/QQMusicApi/compare/v0.2.2..v0.3.0)] - 2025-02-23

### Bug 修复

* **(singer)** 修复地区代码错误 ([03023cf](https://github.com/L-1124/QQMusicApi/commit/03023cf36bf4fef33ec0580ff4e59a437648c570)) by [@liuhangbin](https://github.com/liuhangbin) in [#127](https://github.com/L-1124/QQMusicApi/pull/127)
* 命名错误 ([20d8c27](https://github.com/L-1124/QQMusicApi/commit/20d8c2766b22399bd8f7ad21506d6811981cf47c)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(Singer)** 支持根据首字母来过滤歌手列表 ([61af369](https://github.com/L-1124/QQMusicApi/commit/61af3696c551f61912c93775cb9004f05d527c2f)) by [@liuhangbin](https://github.com/liuhangbin) in [#129](https://github.com/L-1124/QQMusicApi/pull/129)
* **(song)** add get_fav_num function ([ad3b4e5](https://github.com/L-1124/QQMusicApi/commit/ad3b4e5f89f99da680e74cb2c9dd5e56b50a772f)) by [@liuhangbin](https://github.com/liuhangbin) in [#135](https://github.com/L-1124/QQMusicApi/pull/135)
* 支持 Docker 部署 ([0e81cbc](https://github.com/L-1124/QQMusicApi/commit/0e81cbcd5472873c654ea17ba8d938cf0f8b1647)) by [@L-1124](https://github.com/L-1124)
* 新增 `get_singer_list_index` 歌手列表查询 ([803b486](https://github.com/L-1124/QQMusicApi/commit/803b486a91bd2f7b100dc211d3b581430ff91b67)) by [@liguobao](https://github.com/liguobao) in [#124](https://github.com/L-1124/QQMusicApi/pull/124)
* 缓存功能 ([4db7ac8](https://github.com/L-1124/QQMusicApi/commit/4db7ac8ff97052504dba12c2526f6f1894fbf3e6)) by [@L-1124](https://github.com/L-1124)
* 支持 WEB API ([2ed9199](https://github.com/L-1124/QQMusicApi/commit/2ed91995c5d1e906a2951666bb1dd845a35b0e89)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* 重构 Python API ([fc917df](https://github.com/L-1124/QQMusicApi/commit/fc917df2d00a378bbeb0225f9ea520fffa6d54ba)) by [@L-1124](https://github.com/L-1124) in [#110](https://github.com/L-1124/QQMusicApi/pull/110)

### 性能优化

* 优化Session获取 ([e77e87f](https://github.com/L-1124/QQMusicApi/commit/e77e87f2bf958f9391ff1a1f88c85bc3a4526b83)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* API 编写指南 ([dff5819](https://github.com/L-1124/QQMusicApi/commit/dff58197c329ff2e519233d0acb68b7e60b32011)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#110](https://github.com/L-1124/QQMusicApi/pull/110)
* @github-actions[bot]
* @liuhangbin [#127](https://github.com/L-1124/QQMusicApi/pull/127) [#129](https://github.com/L-1124/QQMusicApi/pull/129) [#135](https://github.com/L-1124/QQMusicApi/pull/135)
* @liguobao [#124](https://github.com/L-1124/QQMusicApi/pull/124)
* @renovate[bot] [#101](https://github.com/L-1124/QQMusicApi/pull/101) [#102](https://github.com/L-1124/QQMusicApi/pull/102) [#103](https://github.com/L-1124/QQMusicApi/pull/103) [#104](https://github.com/L-1124/QQMusicApi/pull/104) [#107](https://github.com/L-1124/QQMusicApi/pull/107) [#111](https://github.com/L-1124/QQMusicApi/pull/111) [#113](https://github.com/L-1124/QQMusicApi/pull/113) [#114](https://github.com/L-1124/QQMusicApi/pull/114) [#115](https://github.com/L-1124/QQMusicApi/pull/115) [#116](https://github.com/L-1124/QQMusicApi/pull/116) [#117](https://github.com/L-1124/QQMusicApi/pull/117) [#118](https://github.com/L-1124/QQMusicApi/pull/118) [#119](https://github.com/L-1124/QQMusicApi/pull/119) [#120](https://github.com/L-1124/QQMusicApi/pull/120)

## [[0.2.2](https://github.com/L-1124/QQMusicApi/compare/v0.2.1..v0.2.2)] - 2025-01-25

### Bug 修复

* 逐字歌词丢失换行符 ([6a5072e](https://github.com/L-1124/QQMusicApi/commit/6a5072e5e424ce79635bbf937032256494f8172c)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @github-actions[bot]
* @L-1124

## [[0.2.1](https://github.com/L-1124/QQMusicApi/compare/v0.2.0..v0.2.1)] - 2025-01-04

### Bug 修复

* 修复扫码登录报错 ([bc4d272](https://github.com/L-1124/QQMusicApi/commit/bc4d27209a999e90acf040f0398ec9d5e34e96ae)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* [**breaking**] 不再支持 Python 3.9 ([4d51d23](https://github.com/L-1124/QQMusicApi/commit/4d51d23d282de7e39d5460779462541e378298b7)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* 修改字体链接 ([9bd6ea2](https://github.com/L-1124/QQMusicApi/commit/9bd6ea2b97b648e5306de3eb889012b1774aa945)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @github-actions[bot]
* @renovate[bot] [#99](https://github.com/L-1124/QQMusicApi/pull/99) [#100](https://github.com/L-1124/QQMusicApi/pull/100)

## [[0.2.0](https://github.com/L-1124/QQMusicApi/compare/v0.1.11..v0.2.0)] - 2024-12-28

### Bug 修复

* **(deps)** update dependency cryptography to v44 ([eb2cf36](https://github.com/L-1124/QQMusicApi/commit/eb2cf3610422819c4846b475a4067f1a473e25fc)) by [@renovate[bot]](https://github.com/renovate[bot]) in [#81](https://github.com/L-1124/QQMusicApi/pull/81)
* **(search)** 修复搜索`singer`报错,`audio_album`无结果 ([c3ac3c3](https://github.com/L-1124/QQMusicApi/commit/c3ac3c3e2f2d7eb91fde595bb00518816b520455)) by [@L-1124](https://github.com/L-1124)
* logging 不生效 ([0118697](https://github.com/L-1124/QQMusicApi/commit/01186973a5cbc1fb0b75b0428743fddb786ea861)) by [@L-1124](https://github.com/L-1124)
* QQ 刷新 Credential 失败 ([2901a0c](https://github.com/L-1124/QQMusicApi/commit/2901a0c3df99741be8c35b888eae5bcde34a6239)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(credential)** 从字符串创建 Credential ([025cb30](https://github.com/L-1124/QQMusicApi/commit/025cb3015fd60d56158aef8f0f3ea569cdae73ef)) by [@L-1124](https://github.com/L-1124)
* 支持加密接口 ([768a3f3](https://github.com/L-1124/QQMusicApi/commit/768a3f3d4a0f9ac604777951441a99eb7289fbe2)) by [@L-1124](https://github.com/L-1124)
* 使用`Session`管理请求 ([7485870](https://github.com/L-1124/QQMusicApi/commit/748587083e69659a3571a93ee4e3fedfb5497a58)) by [@L-1124](https://github.com/L-1124) in [#87](https://github.com/L-1124/QQMusicApi/pull/87)

### 功能重构

* 重构`utils.utils`为`utils.common` ([8a99daf](https://github.com/L-1124/QQMusicApi/commit/8a99dafb7f75806a152ea1bd8d95b30ab4b871a4)) by [@L-1124](https://github.com/L-1124)
* 重构 QIMEI 获取 ([7f0aa0f](https://github.com/L-1124/QQMusicApi/commit/7f0aa0ffad5c4617c881ce58f3213a9c2f046084)) by [@L-1124](https://github.com/L-1124)

### 构建配置

* 更新 ruff 配置 ([b81311b](https://github.com/L-1124/QQMusicApi/commit/b81311b8db7fb6a2b82155f3fc5aa51bf65b5959)) by [@L-1124](https://github.com/L-1124)
* 从 PDM 迁移到 UV ([804c992](https://github.com/L-1124/QQMusicApi/commit/804c992ebc1573fe1520846b9a7c90f41b83c144)) by [@L-1124](https://github.com/L-1124) in [#78](https://github.com/L-1124/QQMusicApi/pull/78)
* Update pdm.lock ([e977b5b](https://github.com/L-1124/QQMusicApi/commit/e977b5b4765a731700470486438b364c889526f9)) by [@github-actions[bot]](https://github.com/github-actions[bot]) in [#76](https://github.com/L-1124/QQMusicApi/pull/76)

### 贡献者

* @L-1124 [#78](https://github.com/L-1124/QQMusicApi/pull/78) [#87](https://github.com/L-1124/QQMusicApi/pull/87)
* @github-actions[bot] [#76](https://github.com/L-1124/QQMusicApi/pull/76)
* @renovate[bot] [#81](https://github.com/L-1124/QQMusicApi/pull/81) [#84](https://github.com/L-1124/QQMusicApi/pull/84) [#85](https://github.com/L-1124/QQMusicApi/pull/85) [#86](https://github.com/L-1124/QQMusicApi/pull/86) [#89](https://github.com/L-1124/QQMusicApi/pull/89) [#91](https://github.com/L-1124/QQMusicApi/pull/91) [#92](https://github.com/L-1124/QQMusicApi/pull/92) [#93](https://github.com/L-1124/QQMusicApi/pull/93) [#95](https://github.com/L-1124/QQMusicApi/pull/95)

## [[0.1.11](https://github.com/L-1124/QQMusicApi/compare/v0.1.10..v0.1.11)] - 2024-11-10

### Bug 修复

* 单次获取歌曲链接过多报错 ([e366f6d](https://github.com/L-1124/QQMusicApi/commit/e366f6d842abe94be264bc3e9d62b663cb9afdcc)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124
* @github-actions[bot]

## [[0.1.10](https://github.com/L-1124/QQMusicApi/compare/v0.1.9..v0.1.10)] - 2024-11-09

### 功能更新

* 支持 logging ([35e94ca](https://github.com/L-1124/QQMusicApi/commit/35e94cad6574f11c23bf9bff9a2b9ed23e9882d5)) by [@L-1124](https://github.com/L-1124) in [#73](https://github.com/L-1124/QQMusicApi/pull/73)

### 构建配置

* Update pdm.lock ([299299b](https://github.com/L-1124/QQMusicApi/commit/299299b907ccdf3f5b9ac7052bd207e45bf24c0a)) by [@github-actions[bot]](https://github.com/github-actions[bot]) in [#74](https://github.com/L-1124/QQMusicApi/pull/74)

### 贡献者

* @L-1124 [#72](https://github.com/L-1124/QQMusicApi/pull/72) [#73](https://github.com/L-1124/QQMusicApi/pull/73)
* @github-actions[bot] [#74](https://github.com/L-1124/QQMusicApi/pull/74)

## [[0.1.9](https://github.com/L-1124/QQMusicApi/compare/v0.1.8..v0.1.9)] - 2024-10-26

### Bug 修复

* MVApi 注释错误 ([0ace5cf](https://github.com/L-1124/QQMusicApi/commit/0ace5cf2c6f5b7b03c5f63f396d45be64edfb35b)) by [@L-1124](https://github.com/L-1124)
* 修复获取逐字歌词未解析问题 ([26929f2](https://github.com/L-1124/QQMusicApi/commit/26929f26e4f61c5d5f68161cbe360f437ff50820)) by [@L-1124](https://github.com/L-1124) in [#67](https://github.com/L-1124/QQMusicApi/pull/67)

### 功能更新

* 支持获取专辑封面链接 ([7fe9644](https://github.com/L-1124/QQMusicApi/commit/7fe964427f6c126a70173554bcdc5284e54331b2)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* **(LoginApi)** [**breaking**] 重构 LoginApi ([9244c0e](https://github.com/L-1124/QQMusicApi/commit/9244c0ebe8981ca2a00afb1fe367175b1b1a39c0)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* 自动生成 Release Notes ([5b3dfa6](https://github.com/L-1124/QQMusicApi/commit/5b3dfa6e9ec89ad00c0d88f71b4ac16f8732ef39)) by [@L-1124](https://github.com/L-1124)
* 更新 Readme ([485d988](https://github.com/L-1124/QQMusicApi/commit/485d988c991b833d0f79ae7f86e5d1057fdff0dc)) by [@L-1124](https://github.com/L-1124)
* Update exceptions.md ([a86f4a1](https://github.com/L-1124/QQMusicApi/commit/a86f4a1d918fae7df8bccb25faab5b0751e91ae4)) by [@L-1124](https://github.com/L-1124)

### 构建配置

* 更新依赖版本 ([1a42f97](https://github.com/L-1124/QQMusicApi/commit/1a42f9707939ec86f0d0544ef771875018589782)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#67](https://github.com/L-1124/QQMusicApi/pull/67)
* @github-actions[bot]

## [[0.1.8](https://github.com/L-1124/QQMusicApi/compare/v0.1.7..v0.1.8)] - 2024-10-05

### 功能更新

* `get_song_urls` 更好的 Typing Hints ([02a62f5](https://github.com/L-1124/QQMusicApi/commit/02a62f57d083b2b5d7c98ad5078ede521c99045d)) by [@L-1124](https://github.com/L-1124) in [#62](https://github.com/L-1124/QQMusicApi/pull/62)
* 支持 UserApi ([7a99429](https://github.com/L-1124/QQMusicApi/commit/7a994290cb298a868963d325dccab4a908e5fd9a)) by [@L-1124](https://github.com/L-1124) in [#59](https://github.com/L-1124/QQMusicApi/pull/59)
* 支持检测凭证是否过期 ([3a2b011](https://github.com/L-1124/QQMusicApi/commit/3a2b011445479327dd433bc934685ac0088b1ef7)) by [@L-1124](https://github.com/L-1124) in [#61](https://github.com/L-1124/QQMusicApi/pull/61)
* 支持在事件循环已经运行时同步执行异步代码 ([b8190f5](https://github.com/L-1124/QQMusicApi/commit/b8190f5663ca6c61ff622f18d0c14d065fe5c38d)) by [@L-1124](https://github.com/L-1124) in [#60](https://github.com/L-1124/QQMusicApi/pull/60)
* 支持 ogg 640kbps 获取 ([fe1660e](https://github.com/L-1124/QQMusicApi/commit/fe1660ed86da7e1bb1bbc05b163af4acfd54205e)) by [@L-1124](https://github.com/L-1124) in [#58](https://github.com/L-1124/QQMusicApi/pull/58)

### 功能重构

* 重构 ApiException ([11298e9](https://github.com/L-1124/QQMusicApi/commit/11298e9c3f225b280ad654ab0b63d4c7455dc895)) by [@L-1124](https://github.com/L-1124) in [#64](https://github.com/L-1124/QQMusicApi/pull/64)

### 贡献者

* @L-1124 [#58](https://github.com/L-1124/QQMusicApi/pull/58) [#59](https://github.com/L-1124/QQMusicApi/pull/59) [#60](https://github.com/L-1124/QQMusicApi/pull/60) [#61](https://github.com/L-1124/QQMusicApi/pull/61) [#62](https://github.com/L-1124/QQMusicApi/pull/62) [#64](https://github.com/L-1124/QQMusicApi/pull/64)

## [[0.1.7](https://github.com/L-1124/QQMusicApi/compare/v0.1.6..v0.1.7)] - 2024-09-15

### 功能更新

* 支持 LyricApi ([a5534b5](https://github.com/L-1124/QQMusicApi/commit/a5534b5975bd95e45a5022eafd994362d1046f16)) by [@L-1124](https://github.com/L-1124) in [#56](https://github.com/L-1124/QQMusicApi/pull/56)
* 支持获取 OGG 320kbps ([7d66486](https://github.com/L-1124/QQMusicApi/commit/7d66486379e8009a60514806d1373f51840010be)) by [@L-1124](https://github.com/L-1124) in [#55](https://github.com/L-1124/QQMusicApi/pull/55)
* 支持获取加密和试听文件 ([bb6cf81](https://github.com/L-1124/QQMusicApi/commit/bb6cf816a4bb79c5b846e211f4a216b5764dc4de)) by [@L-1124](https://github.com/L-1124) in [#51](https://github.com/L-1124/QQMusicApi/pull/51)

### 文档更新

* 简化贡献文档 ([3bae431](https://github.com/L-1124/QQMusicApi/commit/3bae4311368f557d3f83e1b34a9efbe84c43b046)) by [@L-1124](https://github.com/L-1124) in [#54](https://github.com/L-1124/QQMusicApi/pull/54)

### 贡献者

* @L-1124 [#51](https://github.com/L-1124/QQMusicApi/pull/51) [#54](https://github.com/L-1124/QQMusicApi/pull/54) [#55](https://github.com/L-1124/QQMusicApi/pull/55) [#56](https://github.com/L-1124/QQMusicApi/pull/56) [#57](https://github.com/L-1124/QQMusicApi/pull/57)

## [[0.1.6](https://github.com/L-1124/QQMusicApi/compare/v0.1.5..v0.1.6)] - 2024-08-25

### Bug 修复

* 注释错误 ([0afd820](https://github.com/L-1124/QQMusicApi/commit/0afd820776e117a0d15c282ec8c258c49d0a48e3)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* 迁移到 httpx ([99fb2d9](https://github.com/L-1124/QQMusicApi/commit/99fb2d9e4a1468da49f155beb4d08d43e99abccb)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* 重构 Api 代码 ([9e63a1e](https://github.com/L-1124/QQMusicApi/commit/9e63a1eb4a8cc01a235545c669881b92bafe5868)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* 优化贡献文档 ([68c23c3](https://github.com/L-1124/QQMusicApi/commit/68c23c32dd98596f67bdc91aeea12892680aa49c)) by [@L-1124](https://github.com/L-1124)
* 更新贡献指南 ([d04053b](https://github.com/L-1124/QQMusicApi/commit/d04053b13d1776054429f5477a6be3aadeef1d16)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#42](https://github.com/L-1124/QQMusicApi/pull/42) [#47](https://github.com/L-1124/QQMusicApi/pull/47) [#48](https://github.com/L-1124/QQMusicApi/pull/48)

## [[0.1.5](https://github.com/L-1124/QQMusicApi/compare/v0.1.4..v0.1.5)] - 2024-08-03

### Bug 修复

* 未使用上下文管理器时报错 ([bc647fa](https://github.com/L-1124/QQMusicApi/commit/bc647fa9a033bf6f661fb633611293f8c84e40c9)) by [@L-1124](https://github.com/L-1124)
* 修复一些小错误 ([1fc449a](https://github.com/L-1124/QQMusicApi/commit/1fc449a8c228a8dcc166efd35b84670550c6c2e4)) by [@L-1124](https://github.com/L-1124)
* v0.1.4 未包含库文件 ([7963f54](https://github.com/L-1124/QQMusicApi/commit/7963f547fbfa5bcdcd90c4776d9f1776211f41fa)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* 增加对 albumId 的支持 ([d81de7f](https://github.com/L-1124/QQMusicApi/commit/d81de7f532940ef3e802d36e3341d1b98d1bc63d)) by [@L-1124](https://github.com/L-1124)

### 文档更新

* 更新 readme ([a454e21](https://github.com/L-1124/QQMusicApi/commit/a454e21183277e0ebf7420cbee76bd549c73c7f0)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124

## [[0.1.4](https://github.com/L-1124/QQMusicApi/compare/v0.1.3..v0.1.4)] - 2024-07-28

### 构建配置

* 更新 pyproject.toml ([aad543b](https://github.com/L-1124/QQMusicApi/commit/aad543b58fe73f46d0eaf6f552dd9a82ad7ca0c5)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#39](https://github.com/L-1124/QQMusicApi/pull/39) [#40](https://github.com/L-1124/QQMusicApi/pull/40) [#41](https://github.com/L-1124/QQMusicApi/pull/41)

## [[0.1.3](https://github.com/L-1124/QQMusicApi/compare/v0.1.2..v0.1.3)] - 2024-07-27

### 文档更新

* 更完善的 API 文档 ([2f62297](https://github.com/L-1124/QQMusicApi/commit/2f62297e19de86e5c6ee7f88f0a58efe74cd2d47)) by [@L-1124](https://github.com/L-1124) in [#38](https://github.com/L-1124/QQMusicApi/pull/38)

### 构建配置

* 迁移依赖管理工具为 PDM ([9262b5c](https://github.com/L-1124/QQMusicApi/commit/9262b5c65ec757329fd729308da28bf47e059951)) by [@L-1124](https://github.com/L-1124) in [#35](https://github.com/L-1124/QQMusicApi/pull/35)

### 贡献者

* @L-1124 [#35](https://github.com/L-1124/QQMusicApi/pull/35) [#36](https://github.com/L-1124/QQMusicApi/pull/36) [#38](https://github.com/L-1124/QQMusicApi/pull/38)

## [[0.1.2](https://github.com/L-1124/QQMusicApi/compare/v0.1.1..v0.1.2)] - 2024-07-21

### Bug 修复

* 部分类型错误 ([f188f6e](https://github.com/L-1124/QQMusicApi/commit/f188f6ef7e034cc3dfef73dd6ab84ad684393fd3)) by [@L-1124](https://github.com/L-1124)
* Fatal error on SSL transport ([81a00c7](https://github.com/L-1124/QQMusicApi/commit/81a00c74893b23946d46bcb5854b46f15c3ebd8f)) by [@L-1124](https://github.com/L-1124)
* python3.9 union syntax ([4475513](https://github.com/L-1124/QQMusicApi/commit/4475513e9849619bb347d3aa776d45cd831707ac)) by [@L-1124](https://github.com/L-1124)
* `Api`传入`Credential`无效 ([eb1fe62](https://github.com/L-1124/QQMusicApi/commit/eb1fe620afa25d68590002c5311eb368a92ca255)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(login)** 添加报错信息，优化二维码获取 ([721546f](https://github.com/L-1124/QQMusicApi/commit/721546f45022edd819fab11c773962cf1db9c0a8)) by [@L-1124](https://github.com/L-1124)
* 更好的错误输出 ([05ea8fe](https://github.com/L-1124/QQMusicApi/commit/05ea8fec7e780195b89d6354af3bb714d1ebb07a)) by [@L-1124](https://github.com/L-1124)
* 懒获取QIMEI36 ([218a740](https://github.com/L-1124/QQMusicApi/commit/218a740136cef98082e840c75a3c4393c2caa0be)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* 重构 `LoginApi` 代码 ([a44d5ab](https://github.com/L-1124/QQMusicApi/commit/a44d5ab35c846aa9483bfa76e94838e78fba4fbb)) by [@L-1124](https://github.com/L-1124) in [#33](https://github.com/L-1124/QQMusicApi/pull/33)
* 重构代码 ([9b17bf6](https://github.com/L-1124/QQMusicApi/commit/9b17bf626094376dbfa314c5ac095db396a1e5a7)) by [@L-1124](https://github.com/L-1124) in [#22](https://github.com/L-1124/QQMusicApi/pull/22)

### 性能优化

* 优化 LoginApi ([bcdae55](https://github.com/L-1124/QQMusicApi/commit/bcdae55e61fb7ee52db03643f235fc6a165e0e27)) by [@L-1124](https://github.com/L-1124)
* 优化 TopApi ([46a1965](https://github.com/L-1124/QQMusicApi/commit/46a196566641d199d12fd2540d0d8575fc9ebf41)) by [@L-1124](https://github.com/L-1124)

### 构建配置

* 移除不必要的开发依赖 ([3d1dd29](https://github.com/L-1124/QQMusicApi/commit/3d1dd292e87dd17c5be4e95d5d50ca23b60e40b7)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#22](https://github.com/L-1124/QQMusicApi/pull/22) [#24](https://github.com/L-1124/QQMusicApi/pull/24) [#25](https://github.com/L-1124/QQMusicApi/pull/25) [#29](https://github.com/L-1124/QQMusicApi/pull/29) [#30](https://github.com/L-1124/QQMusicApi/pull/30) [#31](https://github.com/L-1124/QQMusicApi/pull/31) [#32](https://github.com/L-1124/QQMusicApi/pull/32) [#33](https://github.com/L-1124/QQMusicApi/pull/33) [#34](https://github.com/L-1124/QQMusicApi/pull/34)

## [[0.1.1](https://github.com/L-1124/QQMusicApi/compare/v0.1.0..v0.1.1)] - 2024-07-14

### Bug 修复

* 修改错误注释 ([1a36d71](https://github.com/L-1124/QQMusicApi/commit/1a36d7138c9f21fe13d08e4731922cc68e454cdc)) by [@L-1124](https://github.com/L-1124) in [#21](https://github.com/L-1124/QQMusicApi/pull/21)
* import issue ([cd72cd7](https://github.com/L-1124/QQMusicApi/commit/cd72cd7809d371b2b17117c4c78d8eb31a3327cb)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* **(SingerApi)** 添加 SingerApi Api ([506faaa](https://github.com/L-1124/QQMusicApi/commit/506faaa60f7ec1336dc2532dc4dc2006ed167990)) by [@L-1124](https://github.com/L-1124)
* **(SongApi)** 歌曲Api支持传入Credential ([07e7a09](https://github.com/L-1124/QQMusicApi/commit/07e7a0994ac320d0892f94a6da386684d5c5c7a7)) by [@L-1124](https://github.com/L-1124)
* **(SongApi)** 增加获取 Album, Singer ([606a163](https://github.com/L-1124/QQMusicApi/commit/606a1632a6521c34e50c6631f0a0b6de9d292eb8)) by [@L-1124](https://github.com/L-1124)
* Singer API ([b137846](https://github.com/L-1124/QQMusicApi/commit/b137846ed87d43e15e9078b90203b4e03126d423)) by [@L-1124](https://github.com/L-1124) in [#13](https://github.com/L-1124/QQMusicApi/pull/13)
* 支持 `__repr__` 和 `__str__` ([7959f85](https://github.com/L-1124/QQMusicApi/commit/7959f85b388e8b3150b2123a229ffa8b6aff6730)) by [@L-1124](https://github.com/L-1124)
* 增加获取歌手列表 API ([ae00447](https://github.com/L-1124/QQMusicApi/commit/ae00447e00aec2615781f06a6b421e2e4db77aba)) by [@L-1124](https://github.com/L-1124)
* add Singer API data ([dd641e5](https://github.com/L-1124/QQMusicApi/commit/dd641e5b010cb309875903d6ebe7c3aed8d82926)) by [@L-1124](https://github.com/L-1124)

### 性能优化

* 优化获取多个歌曲播放链接性能 ([2168c07](https://github.com/L-1124/QQMusicApi/commit/2168c0795b3f1d2a6ac9b83fbfb11239bdb0241b)) by [@L-1124](https://github.com/L-1124) in [#14](https://github.com/L-1124/QQMusicApi/pull/14)

### 文档更新

* update readme ([203c264](https://github.com/L-1124/QQMusicApi/commit/203c2648b5510d103a58d6a9857b4d392aa2f97f)) by [@L-1124](https://github.com/L-1124)
* 添加 API 文档 ([b2d2a8e](https://github.com/L-1124/QQMusicApi/commit/b2d2a8eecd2a763ca27d94aa222526b7d08c2a8b)) by [@L-1124](https://github.com/L-1124)
* 更新 TODO ([5b72d8d](https://github.com/L-1124/QQMusicApi/commit/5b72d8da90401644e0224b9c1d9a6dd08eec0c57)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#13](https://github.com/L-1124/QQMusicApi/pull/13) [#14](https://github.com/L-1124/QQMusicApi/pull/14) [#15](https://github.com/L-1124/QQMusicApi/pull/15) [#19](https://github.com/L-1124/QQMusicApi/pull/19) [#20](https://github.com/L-1124/QQMusicApi/pull/20) [#21](https://github.com/L-1124/QQMusicApi/pull/21)

## [0.1.0] - 2024-06-07

### Init

* 初始化 main 分支 ([352c814](https://github.com/L-1124/QQMusicApi/commit/352c814a79d0ae64714a5d0bcddc353f36ab1b44)) by [@L-1124](https://github.com/L-1124)

### 功能更新

* add Top API ([6785b4b](https://github.com/L-1124/QQMusicApi/commit/6785b4b2bc0a729f3291c7b50d6fa35726b6dac2)) by [@L-1124](https://github.com/L-1124)
* add MV API ([016f40b](https://github.com/L-1124/QQMusicApi/commit/016f40b5b3c3f355128275045332cfb9ec0cc864)) by [@L-1124](https://github.com/L-1124)
* add Album API ([e827510](https://github.com/L-1124/QQMusicApi/commit/e827510dc8e3ce2931a90006243dd735adbefefd)) by [@L-1124](https://github.com/L-1124)
* add Songlist API ([5c9b045](https://github.com/L-1124/QQMusicApi/commit/5c9b04558ea3f32037cec62a019f0c4081796b9d)) by [@L-1124](https://github.com/L-1124)
* add Login API ([480656e](https://github.com/L-1124/QQMusicApi/commit/480656e06911267c2ce6f61c5a7f8bb647813e78)) by [@L-1124](https://github.com/L-1124)
* add Song API ([6be6382](https://github.com/L-1124/QQMusicApi/commit/6be638203adc2bc86b6e4b525a4011997174b4f3)) by [@L-1124](https://github.com/L-1124)
* add Search API ([7e71614](https://github.com/L-1124/QQMusicApi/commit/7e71614367995c8e69fa51bdb396f9ae9937ac1f)) by [@L-1124](https://github.com/L-1124)

### 功能重构

* some functions directly return Class Song ([40e2c11](https://github.com/L-1124/QQMusicApi/commit/40e2c11d6f18a73276e2bb675b6a9baabc2f0999)) by [@L-1124](https://github.com/L-1124)

### 构建配置

* update pyproject.toml ([6320fdb](https://github.com/L-1124/QQMusicApi/commit/6320fdbf491f926eb9ce673c5349b8638d64ee75)) by [@L-1124](https://github.com/L-1124)

### 贡献者

* @L-1124 [#10](https://github.com/L-1124/QQMusicApi/pull/10) [#11](https://github.com/L-1124/QQMusicApi/pull/11) [#12](https://github.com/L-1124/QQMusicApi/pull/12)
