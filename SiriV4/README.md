# Siri Pocket Four · 个人实验版

在 iPhone 上用 Shadowrocket 处理 Siri 转交千问的普通文字问题。a-Shell mini 负责本机登录和短期会话配对，绑定后由脚本直接请求 GPT-6.2 Sol。模型和套餐权限取决于账号。本项目独立开发，与 Apple、OpenAI、千问及 Shadowrocket 无官方合作关系。

## 开始前

- 需要系统已有千问问答入口、Shadowrocket、a-Shell mini，以及支持此授权的 ChatGPT 账号。请先阅读 [OpenAI 会员授权说明](https://developers.openai.com/siwc/token-sharing-open-source/)。
- 此功能可消耗套餐额度或可用点数。请先确认账户的用量设置。锁屏期间能够唤醒 Siri 的人也可能使用额度。
- 此方案需要用户自行选择是否信任本机生成的 HTTPS 解密证书。模块仅声明 `prod-yabuli.qianwen.com`。系统对根证书的信任范围可能更广。不要安装陌生证书或开启全域解密。
- 从发布包中仅复制 **SiriV4** 文件夹。每台设备自行生成配对文件并登录。不要接收其他人生成的模块。

## 从 V4.0 升级到 V4.1

1. 说「问千问，退出四号」。先在手机本地单独备份旧的 `four.js`。从新版安装包中**只替换**原目录下的 `four.js`，保留 `Four.module`、`.local-id`、`.registration`。不要将运行过的目录上传到云盘。
2. 在 a-Shell mini 运行 `python3 ~/Documents/SiriV4/retry4.py`。在小火箭当前配置的「脚本 URL」刷新，立即回终端等 `V4 GET SENT 200`，再确认绿勾。按 Ctrl+C 停止下载服务。
3. 保持小火箭连接，说「问千问，检查更新」。应听到当前版本 v4.1.0-beta.1。该指令只在触发时查询 GitHub 最近 30 条发布记录，包含测试版，不会下载或执行新代码。问答需重新登录配对。
4. 若要回退，用备份的旧脚本替换新版，重复第 2 步并重新登录。旧版没有检查更新指令。

## 第一次安装

仅限自己的 iPhone。手机需要联网。电脑和 a-Shell 无需参与绑定后的模型请求。真实可用性以真机测试为准。升级时保留旧版本目录以便回退。不要同时启用多个处理千问问答的模块。

把解压后的 SiriV4 目录放入「我的 iPhone → a-Shell mini」。已通过 USB 安装就不用再复制。关闭 Shadowrocket 的 iCloud 同步、自动更新和请求日志，不使用第三方脚本、外部证书或会解密 OpenAI 域名的配置。不要分享 Four.module、.local-id 或登录网址。

1. 在 a-Shell mini 运行 `python3 ~/Documents/SiriV4/start.py`。第一次在 Continue with ChatGPT? 处直接回车，仅启动脚本下载服务。
2. 从「文件 → 我的 iPhone → a-Shell mini → SiriV4」共享 Four.module 给小火箭，只启用 Pocket Four。确认正在使用的配置已经开启 HTTPS 解密，并连接 VPN。立即切回终端，等 V4 SCRIPT SENT。若脚本 URL 是红叉，在服务运行时点刷新后立刻切回终端。只在本程序运行时下载 four.js。
3. 用 Siri 说“问千问，四号状态”，预期“四号就绪，尚未连接”。如果提示没有本地存储，不要登录。保持 V3 备用。
4. 结束测试进程后再次运行同一命令。接受使用 ChatGPT 套餐或可用点数时输入 yes 回车。在手机 Safari 访问 http://127.0.0.1:18794/start 。只在官方 auth.openai.com 登录。授权后回到终端按回车，等待 SIGNED IN。只在支持地区及可用账号使用。
5. 五分钟内保持终端在前台，说“问千问，开始配对”。首次普通文字问题只领取一次加密会话，不提交给模型。听到“四号已连接”后可关闭 a-Shell mini。不要重新编译模块或刷新脚本。
6. 说“问千问，四号状态”查看剩余时间。锁屏十分钟后再问“问千问，二十九加十八，只说数字”。听到“四号回答。47”才算这次测试成功。未出现“四号回答”不能凭答案本身认定成功。
7. 说“问千问，退出四号”清除本地缓存。需要彻底撤销授权时在 ChatGPT 账户设置撤销 Siri Pocket Four，并清除模块及专用目录。重新登录重复步骤 4 和 5。回退时关闭 Pocket Four，恢复原配置。如不再使用，撤销为本项目添加的证书信任。

## 下载超时

先结束下载服务，再运行 `python3 ~/Documents/SiriV4/retry4.py`。在脚本 URL 页面刷新后立即切回终端。出现 `V4 GET SENT 200` 后确认绿勾并测试“四号状态”。重试程序不能登录，登录时需结束它并回到 start.py。

## 隐私和授权

账号授权包括 openid、profile、email、offline_access、resource.invoke、chatgpt.tokens.use.direct。客户端不持久化刷新令牌，不实现自动续期。注册信息含客户端标识及账号标识摘要，仍属个人数据。任何人都不应该上传运行后的整个目录。不要在 issue 中粘贴登录回调、请求头、日志、模块或配对文件。

## 使用边界

仅处理识别为 Siri 的普通文字问答，包含本轮请求附带的历史文本。未命中规则的请求可能由系统原服务处理。模型固定 gpt-6.2-sol。直接访问 https://api.openai.com/v1/responses ，只接受完整结束事件，不回落到付费 API Key。套餐额度和可用点数可能被消耗。登录使用官方授权流程，授权服务器决定令牌实际有效期。项目以较短者为准，最多使用 30 分钟，预留 30 秒到期余量。过期后首次调用会尝试清理缓存，不保证物理擦除。无自动刷新，授权不成功请勿重复提交问题。

配对服务只绑定 127.0.0.1:18794，最多运行 20 分钟。只给小火箭发送一次经认证加密的访问会话。刷新令牌和 ID 令牌不写入配置。小火箭普通脚本存储只写入密文，解密密钥在本地模块和 .local-id 中。未检测到硬件钥匙串隔离，能同时读到模块和密文的人、被替换的脚本或被攻破的运行环境可能使用该凭据。HTTP 日志、调试代理以及云同步都应保持关闭。锁屏时有权唤醒 Siri 的人也可能占用额度。退出本地会话不等于服务器撤销。

## 来源和许可证

基于 Siri Plan Link v3.5 和 https://github.com/SirilLM/siri-llm 23b1861 的文本解析与响应代码。four.js 包含 TweetNaCl.js。seal.py 由 jfindlay/pure_pynacl 1.0.0 的类型与加密函数合并裁剪，保留 Apache 2.0 许可。ca.pem 来自 certifi 2026.11.20，仅作为本程序的 TLS 验证证书包，不在 iOS 安装。许可见同目录。
https://developers.openai.com/siwc/token-sharing-open-source/profiles-and-sessions
