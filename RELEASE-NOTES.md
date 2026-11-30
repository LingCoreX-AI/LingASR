# 助手体验固件 1.4.0-demo4

- LingASR 1.4.0 + LingTTS SDK 0.4.0，ASR/TTS共用裁剪词典。
- 支持本地中文识别、联网对话与搜索、RGB灯控、自定义HTTP工具及对话记忆。
- 支持文字和语音澄清，配置页可查看识别结果和回复。
- 提供MIT许可的助手应用源码及配套依赖下载工具。
- 提供ZIP、tar.gz和刷写脚本；[下载与使用说明](docs/ASSISTANT-FIRMWARE.md)。

# 助手体验固件 1.4.0-demo3

LingASR 1.4.0与LingTTS SDK 0.4.0配套助手固件，采用共享裁剪词典，支持Wi-Fi配置和本地语音播报。

# LingASR Preview 0.1.0-preview.2

公开 ABI 1。目标 ESP32-S3 N16R8 / ESP-IDF v5.5.6。

- 新增单核／双核推理 API，支持创建时选择及空闲时切换；单核免建数学工作任务。
- 新增内置 VAD 参数配置 API，可调整收句停顿、起声判定、能量门限和切分时长。
- 新增外部人声判定输入 API，可用自己的 VAD 并复用片段管理。
- 保留原有默认行为及已有 API 的函数签名、结构布局。

- 预编译 INT8 ASR SDK，支持本地中文转写、标点及四至八秒窗口。
- WebRTC VAD、自适应噪声门限、停顿切分、保护切分与片段拼接。
- 本地麦克风示例及完整 ASR → Chat Completions → LingTTS 助手 demo。
- Wi-Fi 扫描及多网络保存；连接设置、对话、工具分区配置页。
- ST7789 240×240 转写显示，RGB 工具、可配置 HTTP 工具、服务商支持时的原生搜索、对话压缩及记忆。

