# 版本记录

## [v4.1.0-beta.1](https://github.com/scy23/siri-pocket/releases/tag/v4.1.0-beta.1)

- 新增「问千问，检查更新」。只查询版本，不自动安装。已通过模拟测试，待真机验证。
- [从 V4.0 升级或回退](docs/setup.md#upgrade)。会话上限仍为 30 分钟。
- SiriPocket-v4.1.0-beta.1.zip 的 SHA-256 为 `3bb3845d130ba8b0b392255e41dcbe80f00ccd3b46cb51abfae90b2c64be0a58`。

## [v4.0.0-beta.1](https://github.com/scy23/siri-pocket/releases/tag/v4.0.0-beta.1)

- 使用 a-Shell mini 完成登录，配对后由小火箭独立发起普通文字问答。
- 提供「四号状态」「退出四号」指令和脚本下载重试工具。
- 在一部 iPhone 17 Pro Max 上验证关闭终端及锁屏十分钟后仍有「四号回答」前缀。没有验证所有版本或整夜待机。
- 已知限制包括本地会话最长 30 分钟、需要手动续期、固定使用 GPT-6.2 Sol。模型可用性取决于账号。

### V4.0 安装包校验

文件名为 `SiriPocket-V4-source.zip`。以下 SHA-256 只对应版本页的同名附件，不适用于 GitHub 自动生成的源码归档。

```text
fb7407f2dada5b16726e61ad6e06683ce66976a9ab15d57566a5c3f88b7e8865
```
