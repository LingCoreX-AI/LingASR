# LingASR 语音助手体验固件

在 ESP32-S3 上完成本地中文识别、在线 LLM 对话和本地语音播报，支持联网搜索、RGB 灯控及自定义 HTTP 工具。

| 项目 | 版本或要求 |
| --- | --- |
| 固件 | 1.4.0-demo4 |
| 语音识别 | LingASR 1.4.0 |
| 语音合成 | LingTTS SDK 0.4.0，中文模型1.1.1、前端1.0.1 |
| 开发板 | ESP32-S3 N16R8：16 MiB Flash、8 MiB八线PSRAM |

ASR 与 TTS 共用一份裁剪词典。识别和播报在本地运行；LLM 对话及搜索需要联网。此包可直接烧录，无需安装 ESP-IDF。

下载：[ZIP](https://github.com/LingCoreX-AI/LingASR/releases/download/assistant-v1.4.0-demo4/lingasr-assistant-1.4.0-demo4-n16r8.zip) · [发布页与tar.gz](https://github.com/LingCoreX-AI/LingASR/releases/tag/assistant-v1.4.0-demo4)。

## 准备硬件

需要 INMP441 麦克风、MAX98357A 功放、扬声器、ST7789 240×240 LCD 和 WS2812 RGB。按 [硬件接线说明](HARDWARE.md) 连接，并使用供电稳定的数据 USB 线。

## 烧录

安装 Python，解压下载包，在解压目录运行：

```bash
python -m pip install esptool==4.12.0
python flash.py --port COM5 --dry-run
python flash.py --port COM5
```

COM5 为示例，请替换为实际串口；Linux/WSL 可使用 `/dev/ttyUSB0`。脚本校验文件后，输入 YES 确认烧录。

**升级旧版助手请完整刷入本包，不能只刷应用并混用旧模型。** 烧录脚本不整片擦除，不写入 NVS、PHY 或设备授权区；跨项目使用前建议备份原设备。本固件不支持 OTA。

## 联网与使用

1. 新设备上电后，连接热点 **LingASR-Assistant**，密码 **lingasr1234**，打开 <http://192.168.4.1/>。
2. 在“连接设置”中配置 **2.4GHz Wi-Fi**，以及 LLM 的 **Base URL、Model ID、API Key**。支持兼容 Chat Completions 的接口，可保存多个 Wi-Fi。
3. 保存后，设备自动连接已有网络。通过屏幕或串口显示的局域网 IP 访问配置页；需要重新开启配置热点时，长按 BOOT 约两秒。
4. 麦克风预热约八秒，显示 ready 后即可说话。等待识别、回复和播报结束，再开始下一轮。

- **对话**：查看识别文字与回复，使用“文字测试”检查 LLM 和播报，管理记忆。
- **工具**：配置 RGB 灯控、搜索及最多四个自定义 GET/POST HTTP 工具。
- **BOOT 短按**：暂停/继续；**RST**：重启，保留已保存的配置。

指令不明确时，助手可用文字和语音询问或说明。联网搜索需要所选 LLM 服务商和模型支持原生搜索，普通 Chat Completions 接口不会自动获得搜索能力。

## 应用源码

助手应用代码位于 [examples/voice_assistant](../examples/voice_assistant)，采用MIT许可；[源码构建说明](../examples/voice_assistant/README.md)包含依赖安装、编译和烧录命令。也可下载 [源码ZIP](https://github.com/LingCoreX-AI/LingASR/releases/download/assistant-v1.4.0-demo4/lingasr-assistant-1.4.0-demo4-source.zip)。

## 隐私与许可

下载包不包含用户 Wi-Fi、LLM 配置、API Key 或设备备份。每台设备需自行配置，设置保存在该设备上。对话和工具请求会发送至用户配置的服务；配置页面无用户鉴权，仅在可信网络使用。

公开接入代码采用 MIT。LingASR 核心及部署资源适用 LingASR Preview License 1.0，LingTTS 核心及资源适用 LingTTS Community License 1.0。个人非商业、教学研究及企业内部研发评估免费，商业使用需书面授权。详见 [LICENSE.md](../LICENSE.md)、[NOTICE](NOTICE)、licenses/ 和 third-party-licenses/。
