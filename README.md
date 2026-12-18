![Siri Pocket V4 · iPhone 语音问答](docs/cover.svg)

# Siri Pocket V4.1 Beta 1

简体中文 · [English](README.en.md) · [路线图](ROADMAP.md) · [从 V4.0 升级](docs/setup.md#upgrade)

让 Siri 把「问千问」的普通文字问题交给 GPT-6.2 Sol。**配对完成后，可以关闭 a-Shell mini，锁屏提问。** 手机需要联网，无需电脑常开或自建服务器。

**[下载](https://github.com/scy23/siri-pocket/releases/download/v4.1.0-beta.1/SiriPocket-v4.1.0-beta.1.zip)**　·　[安装与排错](docs/setup.md)　·　[隐私与授权](SECURITY.md)　·　[版本](CHANGELOG.md)

> **测试版 · 每次会话最长 30 分钟。** 使用你本人 ChatGPT 账号的套餐额度或可用点数，不需要另填 API Key。到期后需重新授权。项目没有接管写作工具、图片或相机。

## 怎么知道是 GPT 在回答？

| 对 Siri 说 | 你会听到 |
| --- | --- |
| 问千问，四号状态 | 四号已连接，剩余约……分钟。 |
| 问千问，二十九加十八，只说数字 | 四号回答。47。 |
| 问千问，检查更新 | 当前版本以及是否发现新版。仅查询 GitHub，不会自动安装。 |
| 问千问，退出四号 | 四号本地会话已删除。 |

Siri 卡片上可能仍显示「千问」。请听 **「四号回答」** 前缀，脚本只有收到模型的完整回答后才会加上它。没有前缀时，不能只凭答案判断来源。

## 适合你的手机吗？

- **先试系统入口。** 不装本项目时，Siri 应该已经能把问题交给千问。本项目不能为手机新增这个入口。
- **需要两个 App。** Shadowrocket（小火箭）负责问答，a-Shell mini 在安装和授权时运行。需要 [支持会员授权的 ChatGPT 账号](https://developers.openai.com/siwc/token-sharing-open-source/) 及可用模型。
- **先了解解密范围。** 模块需在自己的手机上对一个指定域名开启 HTTPS 解密。根证书的系统信任范围更广。如果不能接受这个风险，请勿安装。

## 第一次使用

1. **放好文件。** 解压上方安装包，把整个 `SiriV4` 文件夹放在「文件 → 我的 iPhone → a-Shell mini」。
2. **先试运行。** 在 a-Shell mini 执行下方命令，第一次直接按回车。程序在本机生成专属的 `Four.module`。按[安装步骤](docs/setup.md)导入小火箭，确认能听到「四号就绪，尚未连接」。
3. **登录并配对。** 结束试运行，再执行同一命令，输入 `yes`。授权完成后，五分钟内说「问千问，开始配对」。听到「四号已连接」即可关闭终端。

```sh
python3 ~/Documents/SiriV4/start.py
```

**已经安装过？** 会话过期只需[重新登录并配对](docs/setup.md#renew)，不用重新导入模块。不要把别人生成的模块装到你的手机上。

## 真机验证

V4.1 的版本查询已通过模拟测试，尚待真机验证。V4.0 在一部国行 iPhone 17 Pro Max（iOS 27.3、Shadowrocket 2.2.93）上，测试者确认关闭 a-Shell mini 后能听到「四号回答」，锁屏十分钟后再次提问也听到了该前缀。尚未验证所有系统版本、网络和长时间待机场景。

## 代码和许可

[SiriV4](SiriV4) 包含手机端源文件。新增代码采用 [MIT 许可](LICENSE)。Siri 文本解析和响应格式来自 [SirilLM/siri-llm](https://github.com/SirilLM/siri-llm/tree/23b18610cf9debde62db45addc9675fd23b4b366)。感谢原作者 baby 和项目贡献者。其他组件及其许可见[来源说明](SiriV4/README.md)。

独立实验项目，与 Apple、OpenAI、千问及 Shadowrocket 无官方合作关系。
