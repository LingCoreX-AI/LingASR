# LingASR 1.4.0 + LingTTS 0.4.0 助手体验固件

ESP32-S3 N16R8：本地中文语音识别 → 在线 LLM → 本地语音播报。

- 应用：`1.4.0-assistant-tts0.4.0.demo4`。
- ASR：LingASR 1.4.0 的板端 INT8 部署版本，WebRTC VAD。
- TTS：LingTTS SDK 0.4.0，中文模型1.1.1、前端1.0.1，保留中文式 A–Z 读法。
- ASR/TTS 共用一份551,530 B裁剪词典。冻结模型的完整词典FP32评测指标不直接适用于本固件。
- ESP-IDF v5.5.6；需要16 MiB Flash、8 MiB八线PSRAM。GPIO和配件见 [接线说明](HARDWARE.md)。

这是可直接烧录的助手体验包。公开的 Preview SDK 0.1.0-preview.2 仍是独立的接入开发包；用该SDK重新编译旧示例不会自动得到此1.4.0体验固件。

下载：[ZIP](https://github.com/LingCoreX-AI/LingASR/releases/download/assistant-v1.4.0-demo4/lingasr-assistant-1.4.0-demo4-n16r8.zip) · [发布页与tar.gz](https://github.com/LingCoreX-AI/LingASR/releases/tag/assistant-v1.4.0-demo4)。

## 烧录

先按接线说明连接 INMP441、MAX98357A、扬声器、ST7789和RGB。安装Python并进入本包目录：

```bash
python -m pip install esptool==4.12.0
python flash.py --port COM5 --dry-run
python flash.py --port COM5
```

Linux/WSL将COM5替换为实际串口，如 `/dev/ttyUSB0`。原生Windows使用COM串口；WSL应使用已映射的Linux串口。

脚本先校验全部文件，再要求输入YES确认；`--yes`供已确认的自动化刷写使用。下载包另附SHA256校验文件。

**升级旧助手时，请使用本包的全部九个镜像及新分区表。** 新版模型与共享词典分区布局不同，不能只刷app并混用旧资源。脚本不执行整片擦除，不写入NVS、PHY或设备授权分区；会替换应用、分区表及列出的模型资源。跨项目或其他分区布局升级前，请自行备份原设备，旧配置兼容性不作保证。固件不提供OTA。

## 联网与体验

1. 新设备上电后，连接热点 `LingASR-Assistant`，密码 `lingasr1234`，浏览器打开 <http://192.168.4.1/>。
2. 在“连接设置”中配置2.4GHz Wi-Fi和LLM的Base URL、Model ID、API Key。可保存多个Wi-Fi网络。
3. 配置完整后优先连接已有Wi-Fi并使用STA模式。此时通过屏幕或串口显示的局域网IP访问页面。需要重新配置时，长按BOOT约两秒进入热点配置模式。
4. 麦克风约八秒预热后显示ready。说话后等待识别、回复及播报结束，再开始下一轮。短按BOOT暂停/继续，RST重启并保留设置。
5. 网页“文字测试”可以单独检查LLM和播报；“工具”支持RGB、自定义HTTP请求及服务商原生搜索。

DeepSeek原生搜索需要所选服务商和模型支持 `deepseek_web_search`；普通Chat Completions接口不会自动获得搜索能力。搜索须返回本次请求的有效来源证据；HTTP200但没有来源的拒答不算搜索成功。没有完成的必需工具调用会明确报错。

固件使用阿里云NTP，并在时钟未就绪时尽力通过苏宁公开HTTPS接口的Date响应头校时。日期用于理解“今天/明天”；校时失败仍继续搜索，DeepSeek搜索没有客户端日期必填要求。

demo4增加语义决策失败后的文字回复：禁用全部工具，只尝试一次文字解释或澄清；若返回仍为空、被截断、夹带工具调用或请求失败，使用固定的简短说明。回复明确本轮没有执行操作，不会将无效决策变成设备动作或记忆写入。无效响应与取消等路径通过脚本场景验证。

此版本将JSON分配迁到PSRAM，并关闭Wi-Fi AMPDU聚合收发以适配演示中遇到的AP兼容性问题。关闭聚合可能降低峰值吞吐。实际完整助手冷启动后90秒HTTP81/81次成功、断开0、分配失败0，并完成普通问答、澄清、天气搜索播报和麦克风识别对话；这不代表所有AP或长期运行都已经覆盖。

## 隐私与许可

本包不包含用户Wi-Fi密码、API Key、NVS或设备Flash备份。ASR/TTS在本地运行；转写文字、对话及工具数据会发送至用户配置的LLM/HTTP服务。国内校时服务会收到普通网络请求，不接收转写或对话。配置服务无用户鉴权，仅在可信网络使用。

烧录脚本等公开接入代码采用MIT；ASR核心及部署资源适用LingASR Preview License 1.0，LingTTS核心及资源适用LingTTS Community License 1.0。个人非商业、教学研究及企业内部研发评估免费，商业使用需书面授权。见 [LICENSE.md](../LICENSE.md)、[NOTICE](NOTICE)、licenses/ 和 third-party-licenses/。
