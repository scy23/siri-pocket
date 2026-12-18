![Siri Pocket](docs/cover.svg)

# Siri Pocket V4.1 Beta 1

[简体中文](README.md) · English · [Roadmap](ROADMAP.md) · [Release notes](CHANGELOG.md)

Ask Siri a text question through the existing Chinese Qianwen integration. After pairing, Shadowrocket sends the question to GPT-6.2 Sol on your behalf. You can close a-Shell mini and leave your computer off. Your iPhone still needs internet access.

**[Download the iPhone package](https://github.com/scy23/siri-pocket/releases/download/v4.1.0-beta.1/SiriPocket-v4.1.0-beta.1.zip)** · [Setup and troubleshooting in Chinese](docs/setup.md) · [Security](SECURITY.md)

## Before you install

- Siri must already support “问千问” on your device. You need Shadowrocket, a-Shell mini and a [supported ChatGPT account](https://developers.openai.com/siwc/token-sharing-open-source/). Requests can consume plan allowance or credits. Anyone able to invoke Siri on your locked phone may use that allowance.
- The local session lasts **up to 30 minutes**. Sign in and pair again to renew it. The client does not persist a refresh token.
- The module requests HTTPS decryption for `prod-yabuli.qianwen.com`. Trusting a root certificate has wider system implications. Only use a certificate you generate and control. Never install the bundled `ca.pem` on iOS. Disable sync, automatic script updates and request logging. Keep generated files, sign-in links and logs private.
- Siri may still process your input. The script sends supported text and accompanying context to OpenAI. Unmatched requests may reach the original service.

## First run

1. Extract the package and put the `SiriV4` folder in Files → On My iPhone → a-Shell mini. Run the command below. Press Enter at the first prompt for setup only.
2. Share the generated `Four.module` with Shadowrocket. Enable only one Siri module. Verify the script downloaded, review the HTTPS settings above and connect the VPN. Say “问千问，四号状态”.
3. Stop setup with Ctrl+C. Run the command again, type `yes` and open the local start address in Safari. Verify the official OpenAI sign-in domain. Return to the terminal and press Enter when prompted.
4. Within five minutes say “问千问，开始配对”. After confirmation, close the terminal and keep Shadowrocket connected. Try “问千问，二十九加十八，只说数字”. Listen for “四号回答” before the answer. The Siri card may still display Qianwen.

```sh
python3 ~/Documents/SiriV4/start.py
```

Say “问千问，退出四号” to clear the local session. Revoke account access separately if needed. When uninstalling, remove the module and restore your previous certificate settings.

## Upgrade from V4.0

Sign out locally, back up the old `four.js` and replace only that file. Run `python3 ~/Documents/SiriV4/retry4.py`, refresh Script URLs in Shadowrocket and return to the terminal. Wait for `V4 GET SENT 200`, check for a green tick and stop the server. Say “问千问，检查更新” to check GitHub releases, including betas. The check sends no prompt or account credentials to GitHub and installs nothing. Sign in and pair again for questions. To roll back, restore the old script and repeat the refresh.

V4.0 worked in one locked-screen test after ten minutes on an iPhone 17 Pro Max. The V4.1 update check has been tested with simulated responses and still needs device verification.

Independent project. New code is [MIT licensed](LICENSE). See [upstream credits and licenses](SiriV4/README.md).
