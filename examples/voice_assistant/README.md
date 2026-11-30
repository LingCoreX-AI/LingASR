# LingASR 语音助手

应用版本 demo4：LingASR 1.4.0 + LingTTS SDK 0.4.0，适用于 ESP32-S3 N16R8。支持本地识别与播报、在线对话、联网搜索、RGB灯控和自定义HTTP工具。

## 构建与烧录

安装 Python 3.12+ 和 ESP-IDF v5.5.6。在仓库根目录运行：

```bash
python tools/get-assistant-deps.py
idf.py -C examples/voice_assistant -B build/voice_assistant build
idf.py -C examples/voice_assistant -B build/voice_assistant -p COM5 flash monitor
```

COM5请替换为实际串口。下载脚本安装对应版本的预编译组件和模型到 `assistant-deps/`，无需另外运行 `get-sdk.py`。离线安装可使用 `python tools/get-assistant-deps.py --archive <依赖包.tar.gz>`，并将同名 `.sha256` 文件放在压缩包旁。

GPIO可通过 `idf.py -C examples/voice_assistant -B build/voice_assistant menuconfig` 配置。升级时完整刷入本工程的分区表、应用和资源；勿混用其他版本的模型。

## 使用

接线见 [硬件说明](../../docs/HARDWARE.md)。首次启动连接热点 **LingASR-Assistant**（密码 **lingasr1234**），打开 http://192.168.4.1/ ，填写2.4GHz Wi-Fi及LLM的Base URL、Model ID和API Key。需要重新配置时长按BOOT约两秒。

应用代码采用 [MIT](../../licenses/MIT.txt)。预编译核心和模型按各自许可分发，详见 [授权](../../LICENSE.md)。
