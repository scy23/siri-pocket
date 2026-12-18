# 安装与排错

[返回首页](../README.md) · [隐私与授权](../SECURITY.md)

先保留原配置，以便随时回退。请只在自己的设备上操作，关闭小火箭的 iCloud 同步、自动更新和请求日志。安装时不要同时开启多个处理 Siri 问答的模块。

## 1. 生成本机模块

从[版本页](https://github.com/scy23/siri-pocket/releases/tag/v4.1.0-beta.1)下载 **SiriPocket-v4.1.0-beta.1.zip**。解压后把 SiriV4 整个文件夹放在「文件 → 我的 iPhone → a-Shell mini」。确认文件夹里能直接看到 start.py，再打开 a-Shell mini。

```sh
python3 ~/Documents/SiriV4/start.py
```

看到 `Continue with ChatGPT?` 后直接按回车。出现 `TEST ONLY` 表示已启动安装服务。此时才会生成 `Four.module`，安装包里没有这个私人文件。

## 2. 在小火箭里启用

1. 从「文件 → 我的 iPhone → a-Shell mini → SiriV4」长按 `Four.module`，共享到 Shadowrocket。只启用 **Pocket Four** 这一项 Siri 模块。立即切回终端，等待 `V4 SCRIPT SENT`。
2. 确认当前配置里「脚本 URL」的 `four.js` 是绿勾。绿勾只能证明下载成功。
3. 确认你了解[证书风险](../SECURITY.md)后，在当前配置的「HTTPS 解密」中使用本机生成、由你控制的证书。首次安装需在 iOS 设置中安装该描述文件，并在「通用 → 关于本机 → 证书信任设置」核对后信任。切勿安装项目中的 ca.pem。
4. 模块只声明 `prod-yabuli.qianwen.com`。检查其他配置是否扩大了解密范围，避免全域通配符。测试机开启了「通过 HTTP/2 进行中间人攻击」。保存配置并确认小火箭首页显示「已连接」。
5. 问 Siri「问千问，四号状态」。听到「四号就绪，尚未连接」再继续。如果已连接，可以直接提问。

<a id="renew"></a>

## 3. 登录和续用

先在终端按 Ctrl+C 结束试运行。iPhone 软键盘上可点工具栏方框中的 ⌃，再按 C。若旧进程仍占用端口，保存其他工作后关闭并重新打开 a-Shell mini。

```sh
python3 ~/Documents/SiriV4/start.py
```

1. 接受使用本人套餐或可用点数时输入 `yes` 并回车。在同一部手机的 Safari 地址栏输入下方地址。只有本机服务运行时才有效。

   ```text
   http://127.0.0.1:18794/start
   ```

2. 确认跳转到 `auth.openai.com`，按官方页面完成授权。回到 a-Shell mini，出现 `Callback received` 时按回车。
3. 看到 `SIGNED IN` 后，保持终端在前台。**五分钟内**说「嘿 Siri，问千问，开始配对」。首次普通文字请求只用于绑定。若旧会话仍有效，请先说「问千问，退出四号」。
4. 听到「四号已连接」后关闭 a-Shell mini，保持小火箭连接。问「问千问，二十九加十八，只说数字」。听到「四号回答。47」表示收到了完整的模型回复。

<a id="upgrade"></a>

## 从 V4.0 升级到 V4.1

1. 说「问千问，退出四号」。先在手机本地单独备份旧的 `four.js`。从新版安装包中**只替换**原目录下的 `four.js`，保留 `Four.module`、`.local-id`、`.registration`。不要将运行过的目录上传到云盘。
2. 在 a-Shell mini 运行 `python3 ~/Documents/SiriV4/retry4.py`。在小火箭当前配置的「脚本 URL」刷新，立即回终端等 `V4 GET SENT 200`，再确认绿勾。按 Ctrl+C 停止下载服务。
3. 保持小火箭连接，说「问千问，检查更新」。应听到当前版本 v4.1.0-beta.1。该指令只在触发时查询 GitHub 最近 30 条发布记录，包含测试版，不会下载或执行新代码。问答需重新登录配对。
4. 若要回退，用备份的旧脚本替换新版，重复第 2 步并重新登录。旧版没有检查更新指令。

## 遇到问题

| 现象 | 处理 |
| --- | --- |
| 找不到 start.py | 检查解压后是否多套了一层 SiriV4 目录。 |
| 脚本红叉、超时或 Local request error | 按下方方法单独重试下载。通用报错本身无法确定原因。 |
| Address already in use | 先退出上一次运行的服务，避免两个程序占用同一端口。 |
| 返回普通千问答案 | 查看 VPN 连接、当前配置、Pocket Four 勾选状态和脚本绿勾。确认没有重复模块。 |
| 未连接或已到期 | 用「四号状态」检查会话，再做第 3 步。 |
| 四号没有可用的本地存储 | 暂停登录，停用模块并恢复原配置。 |
| 暂时受限或授权被拒 | 查看 [ChatGPT 用量](https://chatgpt.com/settings/usage)及账号模型权限。不要连续重试。 |

### 单独重试下载

结束原进程后运行下方命令。小火箭里刷新「脚本 URL」后立即切回终端，等 `V4 GET SENT 200`，再查看绿勾。此服务只提供脚本下载，登录前需退出。

```sh
python3 ~/Documents/SiriV4/retry4.py
```

## 停用

说「问千问，退出四号」，再停用 Pocket Four 并恢复原配置。彻底卸载时还需[撤销账号授权和证书信任](../SECURITY.md)。
