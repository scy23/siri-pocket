<img src="docs/logo.svg" width="80" alt="Siri Pocket">

# Siri Pocket 路线图 / Roadmap

[中文首页](README.md) · [English](README.en.md) · [版本记录](CHANGELOG.md)

| 版本 | 状态 | 验收目标 |
| --- | --- | --- |
| V4.0 | 已在一台手机验证 | 关闭终端并锁屏十分钟后，提问仍有「四号回答」前缀。 |
| V4.1 | 测试版 | 主动检查更新，网络失败时仍可听到当前版本。旧版脚本可以手动恢复。 |
| V5 | 规划中 | 优先减少重复登录，保留明确的用量提示和随时退出的能力。 |
| V6 | 探索中 | 评估更多系统入口及设备兼容性，尚无发布日期。 |

## V5 的开发顺序

1. **授权期限。** 先评估在官方授权有效期内延长本地会话。只有在安全存储、撤销和到期处理均可验证时才考虑自动续期。
2. **模型和用量。** 允许从账号可用的模型中选择。只有官方接口可用时才显示剩余额度。
3. **中文问答。** 优化语音播报，评估可关闭、可清除的连续对话。
4. **兼容性。** 用独立测试版验证锁屏、断网、过期、退出和回退。保留 V4 发布包。

V5 is planned. Priorities include safe session management, model choice and Chinese follow-up questions. Renewal and usage reporting depend on supported interfaces. V4 releases will remain available for rollback.
