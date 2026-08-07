<img width="398" height="470" alt="屏幕截图 2026-08-07 231502" src="https://github.com/user-attachments/assets/c0d9d177-39e6-4587-8371-1c7441631571" />

# Message Sender

智能消息发送器 - 批量发送预设消息的自动化工具

## 📖 简介 / Introduction

**中文**：Message Sender 是一款基于 Python + Tkinter 的自动化消息发送工具，支持批量发送预设消息、随机发送、循环模式、窗口输入框定位、全局快捷键控制等功能。

**English**: Message Sender is an automated message sending tool built with Python + Tkinter. It supports batch sending of preset messages, random mode, loop mode, window input box positioning, global hotkeys, and more.

---

## 📋 目录 / Table of Contents

- [📖 简介 / Introduction](#-简介--introduction)
- [✨ 主要功能 / Features](#-主要功能--features)
- [📦 运行环境 / Requirements](#-运行环境--requirements)
- [🚀 快速开始 / Quick Start](#-快速开始--quick-start)
- [🎮 主界面预览 / Main Interface](#-主界面预览--main-interface)
- [📝 配置文件说明 / Configuration](#-配置文件说明--configuration)
- [🎯 核心功能使用 / Core Features](#-核心功能使用--core-features)
- [⌨️ 快捷键汇总 / Hotkey Summary](#-快捷键汇总--hotkey-summary)
- [🌐 多语言切换 / Language Switching](#-多语言切换--language-switching)
- [🐛 常见问题 / FAQ](#-常见问题--faq)
- [📂 文件说明 / File Structure](#-文件说明--file-structure)
- [📄 许可证 / License](#-许可证--license)

---

## ✨ 主要功能 / Features

| 中文 | English |
|------|---------|
| 📝 消息管理：从外部 txt 文件加载消息 | 📝 Message Management: Load messages from external txt files |
| 🎲 随机发送：随机选取消息内容 | 🎲 Random Send: Randomly pick messages to send |
| 🔄 循环模式：消息不足时自动从头循环 | 🔄 Loop Mode: Auto-loop when messages are insufficient |
| 📍 定位输入框：自动定位目标窗口的输入框 | 📍 Locate Input Box: Auto-locate the input box of target window |
| ⌨️ 自定义快捷键：支持组合键 | ⌨️ Custom Hotkeys: Support key combinations |
| 🎯 全局快捷键：全局开始/停止发送 | 🎯 Global Hotkeys: Start/stop sending globally |
| 🌐 多语言切换：中英文界面自由切换 | 🌐 Multi-language: Switch between Chinese and English |
| 📌 窗口置顶：保持窗口始终在最前方 | 📌 Window Topmost: Keep window always on top |

---

## 📦 运行环境 / Requirements

- Windows 7 / 8 / 10 / 11
- 无需安装 Python，直接运行 `.exe` 即可
- No Python installation required, just run the `.exe`

---

## 🚀 快速开始 / Quick Start

### 1. 首次运行 / First Run

**中文**：双击 `Message Sender.exe` 启动程序。

**English**: Double-click `Message Sender.exe` to launch the program.

> ⚠️ **注意 / Note**：全局快捷键需要管理员权限。建议右键 exe → **以管理员身份运行**。
> Global hotkeys require administrator privileges. Right-click the exe → **Run as administrator**.

### 2. 创建桌面快捷方式 / Create Desktop Shortcut

**中文**：
1. 右键 `Message Sender.exe` → **发送到** → **桌面快捷方式**
2. 右键桌面快捷方式 → **属性** → **快捷方式** → 点击 **高级**
3. 勾选 **以管理员身份运行** → 确定

**English**:
1. Right-click `Message Sender.exe` → **Send to** → **Desktop (create shortcut)**
2. Right-click the shortcut → **Properties** → **Shortcut** → click **Advanced**
3. Check **Run as administrator** → OK

### 3. 选择消息文件 / Select Message File

**中文**：首次启动会弹出询问窗口：
- 点击 **【是】** → 选择您自己的 `.txt` 消息文件
- 点击 **【否】** → 使用默认消息文件

**English**: On first launch, a dialog will appear:
- Click **【Yes】** → Choose your own `.txt` message file
- Click **【No】** → Use the default message file


### 4.源码运行方式 / Run from Source
### 源码运行方式 / Run from Source

**1. 克隆项目 / Clone the project**
```bash
git clone git@github.com:Shad0wK1ller/Message_Sender.git
cd Message_Sender
```

**2. 创建虚拟环境（推荐）/ Create virtual environment (recommended)**
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Mac / Linux
```

**3. 安装依赖 / Install dependencies**
```bash
pip install -r requirements.txt
```

**4. 运行程序 / Run the program**
```bash
python message.py
```

### 直接运行 EXE（无需 Python）/ Run EXE directly (No Python required)

- 双击 `Message Sender.exe` 即可运行
- 右键 → **以管理员身份运行**（全局快捷键需要管理员权限）
- Double-click `Message Sender.exe` to run
- Right-click → **Run as administrator** (global hotkeys require admin privileges)

---



## 🎮 主界面预览 / Main Interface

```
┌─────────────────────────────────────────────────────────────┐
│  🤖 Message Sender v1.2                                   │
│  ┌─────────────────────────────────────────────────────────┐│
│  │  📝 消息列表 / Message List          共 20 条消息      ││
│  │  1. 你好！很高兴认识你！😊 / Hello! Nice to meet you!   ││
│  │  2. 今天过得怎么样？🌸 / How's your day?               ││
│  │  3. 好久不见！👋 / Long time no see!                   ││
│  │  ...                                                  ││
│  └─────────────────────────────────────────────────────────┘│
│  ┌─────────────────────────────────────────────────────────┐│
│  │  🎮 控制面板 / Control Panel                           ││
│  │  📤 发送总条数：[10]   📍 定位输入框                   ││
│  │  ⏱ 延迟时间：[3] 秒   间隔时间：[1.0] 秒              ││
│  │  ☑ 自动发送   ☑ 循环模式   ☑ 随机发送                 ││
│  │  ⌨️ 发送快捷键：[Ctrl] + [Enter]  →  🔑 Ctrl+Enter    ││
│  └─────────────────────────────────────────────────────────┘│
│  [ 🚀 开始发送 / Start ]  [ ⏹ 停止 / Stop ]              │
│  ✅ 就绪，请设置发送条数 / Ready, set send count    0/0    │
│  ████████████████████████████████████████ 100%            │
│  [刷新] [选择消息文件] [重置配置] [⚙️]                    │
└─────────────────────────────────────────────────────────────┘
```

---

## 📝 配置文件说明 / Configuration

### 消息文件格式 / Message File Format (.txt)

```text
# 注释行 / Comment line (starts with #)
# 每行一条消息 / One message per line

你好！这是第1条消息。 / Hello! This is message 1.
这是第2条消息。 / This is message 2.
这是第3条消息。 / This is message 3.
```

### 配置文件 / Config File (config.json)

**中文**：程序自动生成 `config.json`，保存所有设置。

**English**: The program automatically generates `config.json` to save all settings.

```json
{
  "pre_delay": 3,
  "msg_interval": 1.0,
  "loop_mode": true,
  "random_mode": false,
  "language": "zh"
}
```

| 配置项 / Key | 说明 / Description | 默认值 / Default |
|-------------|-------------------|------------------|
| `pre_delay` | 发送前倒计时秒数 / Countdown seconds before sending | 3 |
| `msg_interval` | 每条消息间隔秒数 / Interval between messages | 1.0 |
| `send_enter` | 自动发送开关 / Auto send switch | true |
| `loop_mode` | 循环模式开关 / Loop mode switch | true |
| `random_mode` | 随机模式开关 / Random mode switch | false |
| `language` | 语言 / Language (zh/en) | zh |
| `topmost` | 窗口置顶 / Window topmost | false |

---

## 🎯 核心功能使用 / Core Features

### 1. 定位输入框 / Locate Input Box

**中文**：点击 **📍 定位输入框** 后：
1. 弹出提示窗口
2. 5秒倒计时后自动捕获鼠标所在窗口
3. 自动查找该窗口中的输入框（`Edit` / `RichEdit20W` / `TextBox`）
4. 如找不到，会提示手动将鼠标移到输入框上定位

**English**: Click **📍 定位输入框 (Locate Input Box)**:
1. A prompt window appears
2. After a 5-second countdown, the program captures the window under the mouse
3. Automatically searches for the input box (`Edit` / `RichEdit20W` / `TextBox`) in that window
4. If not found, it will prompt you to manually move the mouse over the input box

> **用途 / Purpose**：发送时自动点击定位的输入框，然后粘贴并发送消息，无需手动切换窗口。
> Automatically clicks the located input box before sending, then pastes and sends the message.

### 2. 发送快捷键设置 / Send Hotkey Settings

**中文**：在 **⌨️ 发送快捷键** 区域：
- 左侧下拉：修饰键（`无` / `Ctrl` / `Shift` / `Alt` / `其他`）
- 右侧下拉：主键（`Enter` / `S` / `V` / `A` / `其他`）
- 选择 **其他** 后可自定义输入任意按键名称

**English**: In the **⌨️ 发送快捷键 (Send Hotkey)** area:
- Left dropdown: Modifier key (`None` / `Ctrl` / `Shift` / `Alt` / `Other`)
- Right dropdown: Main key (`Enter` / `S` / `V` / `A` / `Other`)
- Select **Other** to customize any key name

### 3. 全局快捷键设置 / Global Hotkey Settings

**中文**：点击底部 **⚙️** 齿轮进入设置界面：

| 功能 / Function | 默认快捷键 / Default | 说明 / Description |
|----------------|---------------------|-------------------|
| 开始发送 / Start | `Ctrl+Alt+1` | 全局启动发送任务 / Start sending globally |
| 停止发送 / Stop | `Ctrl+Alt+2` | 全局停止发送任务 / Stop sending globally |

**中文**：点击 **🎙️ 录制** 后，在3秒内按下您要设置的快捷键组合（最多3个键）。

**English**: Click **🎙️ 录制 (Record)** and press your desired hotkey combination within 3 seconds (max 3 keys).

### 4. 循环模式说明 / Loop Mode

| 模式 / Mode | 行为 / Behavior |
|-------------|-----------------|
| ✅ 开启 / On | 消息不够时自动从头循环，直到完成指定条数 / Auto-loop when messages are insufficient |
| ❌ 关闭 / Off | 消息不够时提示并停止，显示未执行的次数 / Prompt and stop when messages are insufficient |

---

## ⌨️ 快捷键汇总 / Hotkey Summary

| 快捷键 / Hotkey | 功能 / Function | 备注 / Note |
|----------------|-----------------|-------------|
| `Ctrl+Alt+1` | 开始发送 / Start sending | 可在设置中自定义 / Customizable |
| `Ctrl+Alt+2` | 停止发送 / Stop sending | 可在设置中自定义 / Customizable |
| 自定义组合键 / Custom | 发送单条消息 / Send single message | 在控制面板设置 / Set in control panel |

---

## 🌐 多语言切换 / Language Switching

**中文**：
1. 点击底部 **⚙️** 齿轮进入设置界面
2. 在 **语言/Language** 下拉框中选择：
   - `中文` → 切换为中文界面，加载 `messages_ZH.txt`
   - `English` → 切换为英文界面，加载 `messages_EN.txt`
3. 切换后自动刷新消息列表

**English**:
1. Click the **⚙️** gear icon at the bottom to enter settings
2. In the **语言/Language** dropdown, select:
   - `中文` → Switch to Chinese interface, load `messages_ZH.txt`
   - `English` → Switch to English interface, load `messages_EN.txt`
3. The message list will automatically refresh after switching

---

## 🐛 常见问题 / FAQ

### Q1：全局快捷键没反应？
**中文**：需要以**管理员身份运行**程序。右键 exe → **以管理员身份运行**。

**English**: The program needs to be run as **administrator**. Right-click the exe → **Run as administrator**.

### Q2：消息发送失败？
**中文**：检查以下几点：
1. 目标窗口是否已打开
2. 是否已点击 **📍 定位输入框** 定位目标
3. 发送快捷键设置是否正确
4. 目标输入框是否处于可输入状态

**English**: Check the following:
1. Is the target window open?
2. Have you clicked **📍 定位输入框 (Locate Input Box)**?
3. Is the send hotkey set correctly?
4. Is the target input box in an editable state?

### Q3：如何更换消息文件？
**中文**：点击 **📂 选择消息文件**，选择新的 `.txt` 文件即可。

**English**: Click **📂 选择消息文件 (Choose Message File)** and select a new `.txt` file.

### Q4：程序打不开或闪退？
**中文**：检查同目录下是否存在 `messages_ZH.txt` 或 `messages_EN.txt` 文件。

**English**: Check if `messages_ZH.txt` or `messages_EN.txt` exists in the same directory.

### Q5：定位输入框总是不准？
**中文**：程序会自动查找 `Edit` / `RichEdit20W` / `TextBox` 类名的控件。如找不到会提示手动定位，请将鼠标移动到输入框上等待5秒。

**English**: The program automatically searches for controls with class names `Edit`, `RichEdit20W`, or `TextBox`. If not found, it will prompt for manual positioning. Move your mouse over the input box and wait 5 seconds.

---

## 📂 文件说明 / File Structure

| 文件 / File | 说明 / Description |
|-------------|-------------------|
| `Message Sender.exe` | 主程序文件 / Main program file |
| `messages_ZH.txt` | 中文消息文件（可自定义）/ Chinese message file (customizable) |
| `messages_EN.txt` | 英文消息文件（可自定义）/ English message file (customizable) |
| `config.json` | 配置文件（首次运行自动生成）/ Config file (auto-generated on first run) |

---


**中文**：本项目使用 PyInstaller 打包为独立可执行文件，无需安装 Python 环境即可运行。

**English**: This project is packaged as a standalone executable using PyInstaller. No Python environment is required to run it.

```bash
pyinstaller --onefile --windowed --name="Message Sender" --icon="Message-Sender.ico" --add-data "messages_ZH.txt;." --add-data "messages_EN.txt;." --hidden-import=keyboard --hidden-import=win32gui --hidden-import=win32con --hidden-import=win32process --collect-all keyboard --collect-all pyautogui --collect-all pyperclip --collect-all pywin32 message.py
```

---

## 📄 许可证 / License

**中文**：本项目仅限个人学习使用。

**English**: This project is for personal learning use only.

---

*最后更新 / Last Updated: 2026-08-07*
