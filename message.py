# -*- coding: utf-8 -*-
"""
智能消息发送器 v1.3 - 正式版
- 系统原生窗口置顶（标题栏右键菜单）
- 发送快捷键选择（双下拉框，支持自定义）
- 随机发送模式
- 窗口输入框定位功能
- 全局快捷键控制
- 多语言支持（中文/English）
- 默认消息内嵌，不再依赖外部 txt 文件
- 右下角显示默认文本或文件路径，点击路径可打开文件位置
"""

import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk, filedialog
import pyautogui
import pyperclip
import time
import sys
import os
import json
import threading
import random
import subprocess  # 用于打开文件位置

# 尝试导入可选依赖
try:
    import keyboard
    KEYBOARD_AVAILABLE = True
except ImportError:
    KEYBOARD_AVAILABLE = False
    keyboard = None

try:
    import win32gui
    import win32con
    WIN32_AVAILABLE = True
except ImportError:
    WIN32_AVAILABLE = False
    win32gui = None
    win32con = None
    win32process = None

# ==================== 多语言字典 ====================
LANG = {
    'zh': {
        'app_title': '智能消息发送器 v1.3',
        'msg_list': '📝 消息列表',
        'mode': '模式',
        'total_msgs': '共 {} 条消息',
        'mode_seq': '顺序',
        'mode_random': '🎲 随机',
        'control_panel': '🎮 控制面板',
        'send_count': '📤 发送总条数：',
        'locate_btn': '📍 定位输入框',
        'not_located': '📍 未定位',
        'delay_label': '⏱ 延迟时间：',
        'interval_label': '   间隔时间：',
        'seconds': '秒',
        'auto_send': '自动发送',
        'loop_mode': '🔄 循环模式',
        'random_mode': '🎲 随机发送',
        'send_hotkey': '⌨️ 发送快捷键：',
        'start_btn': '🚀 开始发送',
        'stop_btn': '⏹ 停止',
        'status_ready': '✅ 就绪，请设置发送条数',
        'refresh_btn': '🔄 刷新消息列表',
        'choose_file_btn': '📂 选择消息文件',
        'reset_config_btn': '⚙️ 重置配置',
        'settings_btn': '⚙️',
        'settings_title': '设置 - Settings',
        'lang_label': '🌐 语言 / Language',
        'lang_zh': '中文',
        'lang_en': 'English',
        'start_hotkey_label': '▶ 开始发送 / Start',
        'stop_hotkey_label': '⏹ 停止发送 / Stop',
        'hotkey_label': '快捷键 / Hotkey：',
        'record_btn': '🎙️ 录制',
        'reset_hotkeys_btn': '🔄 重置快捷键',
        'save_btn': '💾 保存',
        'cancel_btn': '❌ 取消',
        'hotkey_tip': '💡 点击【录制】后，在3秒内按下您要设置的快捷键组合（最多3个键）',
        'locate_tip': '请在 5 秒内将鼠标移动到目标窗口上（不要点击），\n程序将自动捕获窗口。',
        'locate_countdown': '⏳ 5秒后捕获窗口，请移动鼠标到目标窗口...',
        'locate_searching': '🔍 正在窗口 [{}] 中查找输入框...',
        'locate_found': '✅ 已定位窗口 [{}] 的输入框',
        'locate_not_found': '未在窗口 [{}] 中找到输入框。\n请在 5 秒内将鼠标移动到输入框上，程序将捕获位置。',
        'locate_manual': '⏳ 5秒后捕获输入框位置，请移动鼠标...',
        'locate_manual_done': '✅ 已手动定位输入框: ({}, {})',
        'locate_fail': '定位失败: {}',
        'locate_win32_error': 'win32gui 未安装，请运行: pip install pywin32',
        'locate_no_window': '未能获取到窗口，请重试',
        'locate_no_title': '所选窗口没有标题，请重新选择',
        'file_label': '📄 {}',
        'default_content': '默认文本',
        'choose_file_ask': '是否选择消息文件？\n\n点击【确定】选择您的消息文件\n点击【取消】使用默认消息文件',
        'msg_count': '共 {} 条消息',
        'no_messages': '⚠ 没有找到消息，请检查文件：{}',
        'warning_title': '警告',
        'error_title': '错误',
        'info_title': '信息',
        'start_sending': '🚀 开始发送 ({}, {}, 快捷键: {})...',
        'send_success': '✅ [{}/{}] {} 发送成功',
        'send_fail': '❌ 发送失败: {}',
        'send_complete': '✅ 发送完成！共发送 {} 条消息',
        'send_stopped': '⏹ 已停止，发送了 {} 条',
        'send_finished': '完成',
        'send_warning': '消息不足',
        'send_warning_text': '当前只有 {} 条消息，但需要发送 {} 条。\n未启用循环模式，只能发送 {} 条。\n\n是否继续发送？\n点击【是】发送 {} 条后停止\n点击【否】取消发送',
        'no_messages_warn': '没有要发送的消息！',
        'invalid_count': '发送条数必须大于0！',
        'invalid_number': '请输入有效的数字！',
        'invalid_delay': '延迟时间请输入有效数字！',
        'hotkey_empty': '快捷键不能为空！',
        'reset_confirm': '重置所有配置到默认值？',
        'reset_hotkey_confirm': '重置快捷键到默认值？\n开始: ctrl+alt+1\n停止: ctrl+alt+2',
        'save_success': '快捷键设置已保存！',
        'reset_success': '配置已重置',
        'lang_switched': '✅ 已切换到 {} 模式，已加载对应消息文件',
        'file_switched': '✅ 已切换到消息文件: {}',
        'record_hint': '请在3秒内按下快捷键...',
        'record_keys': '按下的键: {}',
        'record_done': '✅ 已录制: {}',
        'record_none': '❌ 未检测到按键',
        'keyboard_error': 'keyboard 未安装，请运行: pip install keyboard',
        'closing_confirm': '正在发送中，确定要退出吗？',
        'file_not_exist': '文件不存在',
    },
    'en': {
        'app_title': 'Smart Message Sender v1.3',
        'msg_list': '📝 Message List',
        'mode': 'Mode',
        'total_msgs': 'Total {} messages',
        'mode_seq': 'Sequential',
        'mode_random': '🎲 Random',
        'control_panel': '🎮 Control Panel',
        'send_count': '📤 Total messages to send:',
        'locate_btn': '📍 Locate Input Box',
        'not_located': '📍 Not Located',
        'delay_label': '⏱ Delay time:',
        'interval_label': '   Interval:',
        'seconds': 's',
        'auto_send': 'Auto Send',
        'loop_mode': '🔄 Loop Mode',
        'random_mode': '🎲 Random Send',
        'send_hotkey': '⌨️ Send Hotkey:',
        'start_btn': '🚀 Start Sending',
        'stop_btn': '⏹ Stop',
        'status_ready': '✅ Ready, set send count',
        'refresh_btn': '🔄 Refresh List',
        'choose_file_btn': '📂 Choose Message File',
        'reset_config_btn': '⚙️ Reset Config',
        'settings_btn': '⚙️',
        'settings_title': 'Settings',
        'lang_label': '🌐 Language',
        'lang_zh': 'Chinese',
        'lang_en': 'English',
        'start_hotkey_label': '▶ Start Sending',
        'stop_hotkey_label': '⏹ Stop Sending',
        'hotkey_label': 'Hotkey:',
        'record_btn': '🎙️ Record',
        'reset_hotkeys_btn': '🔄 Reset Hotkeys',
        'save_btn': '💾 Save',
        'cancel_btn': '❌ Cancel',
        'hotkey_tip': '💡 Click [Record] and press your hotkey combination within 3 seconds (max 3 keys)',
        'locate_tip': 'Move mouse to target window within 5 seconds (do not click),\nthe program will capture the window automatically.',
        'locate_countdown': '⏳ Capturing window in 5s, move mouse to target window...',
        'locate_searching': '🔍 Searching for input box in window [{}]...',
        'locate_found': '✅ Located input box in window [{}]',
        'locate_not_found': 'No input box found in window [{}].\nMove mouse to the input box within 5 seconds, program will capture the position.',
        'locate_manual': '⏳ Capturing input box position in 5s, move mouse...',
        'locate_manual_done': '✅ Manually located input box at ({}, {})',
        'locate_fail': 'Location failed: {}',
        'locate_win32_error': 'win32gui not installed, please run: pip install pywin32',
        'locate_no_window': 'Failed to get window, please retry',
        'locate_no_title': 'Selected window has no title, please reselect',
        'file_label': '📄 {}',
        'default_content': 'Default Content',
        'choose_file_ask': 'Select message file?\n\nClick [OK] to choose your file\nClick [Cancel] to use default file',
        'msg_count': 'Total {} messages',
        'no_messages': '⚠ No messages found, check file: {}',
        'warning_title': 'Warning',
        'error_title': 'Error',
        'info_title': 'Information',
        'start_sending': '🚀 Start sending ({}, {}, hotkey: {})...',
        'send_success': '✅ [{}/{}] {} sent successfully',
        'send_fail': '❌ Send failed: {}',
        'send_complete': '✅ Send complete! Sent {} messages',
        'send_stopped': '⏹ Stopped, sent {} messages',
        'send_finished': 'Complete',
        'send_warning': 'Insufficient Messages',
        'send_warning_text': 'Only {} messages available, but {} required.\nLoop mode disabled, can only send {}.\n\nContinue?\nClick [Yes] to send {} then stop\nClick [No] to cancel',
        'no_messages_warn': 'No messages to send!',
        'invalid_count': 'Send count must be greater than 0!',
        'invalid_number': 'Please enter a valid number!',
        'invalid_delay': 'Please enter a valid delay time!',
        'hotkey_empty': 'Hotkey cannot be empty!',
        'reset_confirm': 'Reset all settings to defaults?',
        'reset_hotkey_confirm': 'Reset hotkeys to defaults?\nStart: ctrl+alt+1\nStop: ctrl+alt+2',
        'save_success': 'Hotkey settings saved!',
        'reset_success': 'Config has been reset',
        'lang_switched': '✅ Switched to {} mode, loaded corresponding message file',
        'file_switched': '✅ Switched to message file: {}',
        'record_hint': 'Press hotkey within 3 seconds...',
        'record_keys': 'Keys pressed: {}',
        'record_done': '✅ Recorded: {}',
        'record_none': '❌ No key detected',
        'keyboard_error': 'keyboard not installed, please run: pip install keyboard',
        'closing_confirm': 'Sending in progress, are you sure you want to exit?',
        'file_not_exist': 'File not found',
    }
}

class MessageSenderApp:
    def __init__(self, root):
        self.root = root
        self.lang = 'zh'
        self.text = LANG['zh']
        self.root.title(self.text['app_title'])
        self.root.geometry("800x900")
        self.root.resizable(True, True)
        
        # ===== 设置窗口图标（兼容打包） =====
        try:
            # 判断是否被打包
            if hasattr(sys, '_MEIPASS'):
                icon_path = os.path.join(sys._MEIPASS, 'Message-Sender.ico')
            else:
                icon_path = 'Message-Sender.ico'
            
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except:
            pass
        
        # ========== 内嵌默认消息 ==========
        self.default_msgs_zh = [
            "你好！很高兴认识你！😊",
            "你好呀，今天过得怎么样？🌸",
            "嗨！好久不见，最近还好吗？👋",
            "早上好！新的一天加油哦！🌅",
            "下午好！工作辛苦了，休息一下吧！☕",
            "晚上好！今天过得开心吗？🌙",
            "你好，请问有什么可以帮你的吗？🤝",
            "很高兴见到你！希望我们能成为朋友！🌟",
            "感谢你的帮助，真的很感激！🙏",
            "祝你有美好的一天！🌈",
            "你好！今天天气真不错！☀️",
            "嗨！你的笑容真好看！😄",
            "你好呀，很高兴和你聊天！💬",
            "向你问好！愿你万事如意！🍀",
            "哈喽！最近有什么新鲜事吗？✨",
            "你好！欢迎来到我们的大家庭！🏠",
            "早上好！今天也要元气满满！💪",
            "下午好！享受这个美好的下午吧！🌿",
            "晚上好！愿你有个好梦！🌙",
            "感恩遇见你！祝你天天开心！❤️"
        ]
        self.default_msgs_en = [
            "Hello! Nice to meet you! 😊",
            "Hi there! How's your day going? 🌸",
            "Hey! Long time no see, how have you been? 👋",
            "Good morning! Have a great day ahead! 🌅",
            "Good afternoon! Take a break, you've earned it! ☕",
            "Good evening! Did you have a good day? 🌙",
            "Hello! How can I help you today? 🤝",
            "Nice to meet you! Hope we can be friends! 🌟",
            "Thank you for your help! I really appreciate it! 🙏",
            "Have a wonderful day! 🌈",
            "Hello! The weather is lovely today! ☀️",
            "Hey! You have a great smile! 😄",
            "Hi! It's great to chat with you! 💬",
            "Greetings! Wishing you all the best! 🍀",
            "Hey there! Any news lately? ✨",
            "Hello! Welcome to our family! 🏠",
            "Good morning! Stay energetic today! 💪",
            "Good afternoon! Enjoy this beautiful afternoon! 🌿",
            "Good evening! Sweet dreams to you! 🌙",
            "Grateful to meet you! Wishing you happiness every day! ❤️"
        ]
        # ===================================
        
        # 窗口置顶状态
        self.topmost_var = tk.BooleanVar(value=False)
        
        # 目标窗口句柄和输入框位置
        self.target_window_handle = None
        self.target_input_pos = None
        self.target_window_title = "未定位"
        
        # 全局快捷键
        self.global_hotkeys = {
            'start': 'ctrl+alt+1',
            'stop': 'ctrl+alt+2'
        }
        self.hotkey_registered = False
        self.settings_open = False
        self.settings_window = None
        
        # 配置文件
        self.config_file = 'config.json'
        self.config = self.load_config()
        self.messages = []
        self.is_sending = False
        
        # 语言设置 - 兼容旧配置
        lang_val = self.config.get('language', 'zh')
        if lang_val not in LANG:
            lang_val = 'zh'
        self.lang = lang_val
        self.text = LANG[self.lang]
        
        # ===== 新增：标记是否使用默认消息 =====
        self.using_default_messages = True
        
        # 创建UI
        self.create_widgets()
        
        # 加载消息
        self.load_messages()
        
        # 恢复之前的置顶状态
        if self.config.get('topmost', False):
            self.topmost_var.set(True)
            self.root.attributes('-topmost', True)
            self.topmost_btn.config(bg='#4CAF50', text='📌 已置顶', fg='white')
        
        # 注册全局快捷键
        if KEYBOARD_AVAILABLE:
            self.register_global_hotkeys()
        else:
            print("⚠️ keyboard 未安装，全局快捷键功能不可用")
        
        # 启动后弹窗选择消息文件（若为默认名称则询问）
        self.root.after(500, self.choose_message_file_on_startup)
        
        # 更新UI语言（初始）
        self.update_ui_language()
        
    def load_config(self):
        """加载配置"""
        default_config = {
            'pre_delay': 3,
            'msg_interval': 1.0,
            'send_enter': True,
            'message_file': '',  # 仅用于记录，但不再强制要求存在
            'encoding': 'UTF-8',
            'topmost': False,
            'loop_mode': True,
            'random_mode': False,
            'send_key': '无',
            'send_modifier': '无',
            'send_main_key': 'Enter',
            'global_hotkey_start': 'ctrl+alt+1',
            'global_hotkey_stop': 'ctrl+alt+2'
        }
        
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    default_config.update(config)
            except:
                pass
        
        self.global_hotkeys['start'] = default_config.get('global_hotkey_start', 'ctrl+alt+1')
        self.global_hotkeys['stop'] = default_config.get('global_hotkey_stop', 'ctrl+alt+2')
        
        return default_config
    
    def choose_message_file_on_startup(self):
        """启动时选择消息文件"""
        saved_path = self.config.get('message_file', '')
        # 如果已经保存了自定义路径且文件存在，不再询问
        if saved_path and os.path.exists(saved_path):
            return
        
        result = messagebox.askyesno(
            self.text['info_title'],
            self.text['choose_file_ask']
        )
        
        if result:
            self.choose_message_file()
        else:
            # 取消则使用默认消息
            self.using_default_messages = True
            self.config['message_file'] = ''
            self.save_config()
            self.load_messages()
            self.update_file_label()
    
    def save_config(self):
        """保存配置"""
        try:
            self.config['pre_delay'] = float(self.delay_var.get())
            self.config['msg_interval'] = float(self.interval_var.get())
            self.config['send_enter'] = self.enter_var.get()
            self.config['random_mode'] = self.random_var.get()
            self.config['topmost'] = self.topmost_var.get()
            self.config['loop_mode'] = self.auto_loop_var.get()
            
            self.config['send_modifier'] = self.modifier_var.get().strip()
            self.config['send_main_key'] = self.main_key_var.get().strip()
            
            self.config['global_hotkey_start'] = self.global_hotkeys['start']
            self.config['global_hotkey_stop'] = self.global_hotkeys['stop']
            
            self.config['language'] = self.lang
            
            if 'message_file' in self.config:
                self.config['message_file'] = self.config['message_file'].replace('\\', '/')
            
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
        except:
            pass
    
    def register_global_hotkeys(self):
        if not KEYBOARD_AVAILABLE:
            return
        try:
            if self.hotkey_registered:
                keyboard.unhook_all_hotkeys()
                self.hotkey_registered = False
            
            start_key = self.global_hotkeys.get('start', 'ctrl+alt+1')
            keyboard.add_hotkey(start_key, self.start_sending)
            
            stop_key = self.global_hotkeys.get('stop', 'ctrl+alt+2')
            keyboard.add_hotkey(stop_key, self.stop_sending)
            
            self.hotkey_registered = True
            print(f"✅ 全局快捷键已注册: 开始={start_key}, 停止={stop_key}")
        except Exception as e:
            print(f"⚠️ 注册全局快捷键失败: {e}")
            self.hotkey_registered = False
    
    def unregister_global_hotkeys(self):
        if not KEYBOARD_AVAILABLE:
            return
        try:
            keyboard.unhook_all_hotkeys()
            self.hotkey_registered = False
        except:
            pass
    
    def create_widgets(self):
        """创建UI控件（只创建，文字稍后更新）"""
        # 标题栏
        title_frame = tk.Frame(self.root, bg='#2196F3', height=50)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)

        self.title_label = tk.Label(title_frame, text="", font=('微软雅黑', 16, 'bold'), fg='white', bg='#2196F3')
        self.title_label.pack(side=tk.LEFT, padx=15, pady=10)

        close_btn = tk.Button(title_frame, text="✕", command=self.on_closing,
                            font=('微软雅黑', 11, 'bold'), bg='#2196F3', fg='white',
                            cursor='hand2', relief=tk.FLAT, padx=8, pady=0,
                            activebackground='#D32F2F')
        close_btn.pack(side=tk.RIGHT, padx=5, pady=8)

        min_btn = tk.Button(title_frame, text="─", command=self.minimize_window,
                            font=('微软雅黑', 12, 'bold'), bg='#2196F3', fg='white',
                            cursor='hand2', relief=tk.FLAT, padx=8, pady=0,
                            activebackground='#1976D2')
        min_btn.pack(side=tk.RIGHT, padx=5, pady=8)

        self.topmost_btn = tk.Button(title_frame, text="📌 置顶", command=self.toggle_topmost,
                                    font=('微软雅黑', 9, 'bold'), bg='#FFC107', fg='black',
                                    cursor='hand2', relief=tk.FLAT, padx=10, pady=2)
        self.topmost_btn.pack(side=tk.RIGHT, padx=10, pady=8)

        self.settings_btn = tk.Button(title_frame, text="⚙️", command=self.open_settings,
                                    font=('微软雅黑', 12), bg='#2196F3', fg='white',
                                    cursor='hand2', relief=tk.FLAT, padx=8, pady=0,
                                    activebackground='#1976D2')
        self.settings_btn.pack(side=tk.RIGHT, padx=5, pady=8)

        # 主框架
        main_frame = tk.Frame(self.root, padx=10, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # 消息预览区域
        self.preview_frame = tk.LabelFrame(main_frame, text="", font=('微软雅黑', 10, 'bold'))
        self.preview_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        info_frame = tk.Frame(self.preview_frame)
        info_frame.pack(fill=tk.X, padx=5, pady=5)

        self.msg_count_label = tk.Label(info_frame, text="", font=('微软雅黑', 9), fg='gray')
        self.msg_count_label.pack(side=tk.LEFT)

        self.mode_label = tk.Label(info_frame, text="", font=('微软雅黑', 9), fg='blue')
        self.mode_label.pack(side=tk.RIGHT)

        self.message_text = scrolledtext.ScrolledText(self.preview_frame, height=10,
                                                    font=('微软雅黑', 9), state='disabled')
        self.message_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=(0, 5))

        # 控制面板
        self.control_frame = tk.LabelFrame(main_frame, text="", font=('微软雅黑', 10, 'bold'))
        self.control_frame.pack(fill=tk.X, pady=(0, 10))

        # 第一行
        row1 = tk.Frame(self.control_frame)
        row1.pack(fill=tk.X, padx=10, pady=8)

        self.send_count_label = tk.Label(row1, text="", font=('微软雅黑', 10))
        self.send_count_label.pack(side=tk.LEFT)

        self.count_var = tk.StringVar(value="10")
        count_entry = tk.Entry(row1, textvariable=self.count_var, width=8, font=('微软雅黑', 10))
        count_entry.pack(side=tk.LEFT, padx=5)

        self.location_btn = tk.Button(row1, text="", command=self.locate_input_box,
                                    font=('微软雅黑', 9), bg='#FF9800', fg='white',
                                    cursor='hand2', relief=tk.FLAT, padx=8, pady=2)
        self.location_btn.pack(side=tk.LEFT, padx=(10, 5))

        self.location_display_label = tk.Label(row1, text="", font=('微软雅黑', 9), fg='gray')
        self.location_display_label.pack(side=tk.LEFT, padx=5)

        # 第二行
        row2 = tk.Frame(self.control_frame)
        row2.pack(fill=tk.X, padx=10, pady=5)

        self.delay_label = tk.Label(row2, text="", font=('微软雅黑', 10))
        self.delay_label.pack(side=tk.LEFT)

        self.delay_var = tk.StringVar(value=str(self.config.get('pre_delay', 3)))
        delay_entry = tk.Entry(row2, textvariable=self.delay_var, width=6, font=('微软雅黑', 10))
        delay_entry.pack(side=tk.LEFT, padx=5)

        self.sec1_label = tk.Label(row2, text="", font=('微软雅黑', 10))
        self.sec1_label.pack(side=tk.LEFT, padx=5)

        self.interval_label = tk.Label(row2, text="", font=('微软雅黑', 10))
        self.interval_label.pack(side=tk.LEFT, padx=(15,0))

        self.interval_var = tk.StringVar(value=str(self.config.get('msg_interval', 1.0)))
        interval_entry = tk.Entry(row2, textvariable=self.interval_var, width=6, font=('微软雅黑', 10))
        interval_entry.pack(side=tk.LEFT, padx=5)

        self.sec2_label = tk.Label(row2, text="", font=('微软雅黑', 10))
        self.sec2_label.pack(side=tk.LEFT, padx=5)

        # 第三行
        row3 = tk.Frame(self.control_frame)
        row3.pack(fill=tk.X, padx=10, pady=8)

        self.enter_var = tk.BooleanVar(value=self.config.get('send_enter', True))
        self.auto_send_check = tk.Checkbutton(row3, text="", variable=self.enter_var,
                                            font=('微软雅黑', 10))
        self.auto_send_check.pack(side=tk.LEFT)

        self.auto_loop_var = tk.BooleanVar(value=self.config.get('loop_mode', False))
        self.loop_check = tk.Checkbutton(row3, text="", variable=self.auto_loop_var,
                                        command=self.on_loop_toggle, font=('微软雅黑', 10))
        self.loop_check.pack(side=tk.LEFT, padx=(20,0))

        self.random_var = tk.BooleanVar(value=self.config.get('random_mode', False))
        self.random_check = tk.Checkbutton(row3, text="", variable=self.random_var,
                                        command=self.on_random_toggle, font=('微软雅黑', 10))
        self.random_check.pack(side=tk.LEFT, padx=(20,0))

        # 第四行
        row4 = tk.Frame(self.control_frame)
        row4.pack(fill=tk.X, padx=10, pady=8)

        self.send_hotkey_label = tk.Label(row4, text="", font=('微软雅黑', 10))
        self.send_hotkey_label.pack(side=tk.LEFT)

        modifier_options = ['无', 'Ctrl', 'Shift', 'Alt', '其他']
        self.modifier_var = tk.StringVar(value=self.config.get('send_modifier', '无'))
        self.modifier_frame = tk.Frame(row4)
        self.modifier_frame.pack(side=tk.LEFT, padx=(5, 2))
        self.modifier_combo = ttk.Combobox(self.modifier_frame, textvariable=self.modifier_var,
                                        values=modifier_options, width=10, state='readonly',
                                        font=('微软雅黑', 10))
        self.modifier_combo.pack(side=tk.LEFT)
        self.modifier_combo.bind('<<ComboboxSelected>>', self.on_modifier_selected)
        self.modifier_custom_entry = tk.Entry(self.modifier_frame, width=10, font=('微软雅黑', 10))
        modifier_val = self.config.get('send_modifier', '无')
        if modifier_val not in modifier_options:
            self.modifier_custom_entry.pack(side=tk.LEFT, padx=(2,0))
            self.modifier_custom_entry.insert(0, modifier_val)
            self.modifier_var.set('其他')
            self.modifier_custom_entry.bind('<KeyRelease>', self.on_key_changed)
        else:
            self.modifier_custom_entry.pack_forget()

        tk.Label(row4, text="+", font=('微软雅黑', 12, 'bold')).pack(side=tk.LEFT, padx=2)

        main_key_options = ['Enter', 'S', 'V', 'A', 'C', 'X', 'Z', 'Space', 'Tab', 'Escape', '其他']
        self.main_key_var = tk.StringVar(value=self.config.get('send_main_key', 'Enter'))
        self.main_key_frame = tk.Frame(row4)
        self.main_key_frame.pack(side=tk.LEFT, padx=(2,5))
        self.main_key_combo = ttk.Combobox(self.main_key_frame, textvariable=self.main_key_var,
                                        values=main_key_options, width=10, state='readonly',
                                        font=('微软雅黑', 10))
        self.main_key_combo.pack(side=tk.LEFT)
        self.main_key_combo.bind('<<ComboboxSelected>>', self.on_main_key_selected)
        self.main_key_custom_entry = tk.Entry(self.main_key_frame, width=10, font=('微软雅黑', 10))
        main_key_val = self.config.get('send_main_key', 'Enter')
        if main_key_val not in main_key_options:
            self.main_key_custom_entry.pack(side=tk.LEFT, padx=(2,0))
            self.main_key_custom_entry.insert(0, main_key_val)
            self.main_key_var.set('其他')
            self.main_key_custom_entry.bind('<KeyRelease>', self.on_key_changed)
        else:
            self.main_key_custom_entry.pack_forget()

        self.key_display_label = tk.Label(row4, text="", font=('微软雅黑', 9, 'bold'), fg='#2196F3')
        self.key_display_label.pack(side=tk.LEFT, padx=10)
        self.update_key_display()

        # 按钮区域
        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=5)

        self.start_btn = tk.Button(btn_frame, text="", command=self.start_sending,
                                font=('微软雅黑', 12, 'bold'), bg='#4CAF50', fg='white',
                                height=2, cursor='hand2')
        self.start_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,5))

        self.stop_btn = tk.Button(btn_frame, text="", command=self.stop_sending,
                                font=('微软雅黑', 12, 'bold'), bg='#f44336', fg='white',
                                height=2, cursor='hand2', state='disabled')
        self.stop_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5,0))

        # 状态栏
        status_frame = tk.Frame(main_frame)
        status_frame.pack(fill=tk.X, pady=(10,0))

        self.status_label = tk.Label(status_frame, text="", font=('微软雅黑', 10), fg='green', anchor='w')
        self.status_label.pack(side=tk.LEFT, fill=tk.X, expand=True)

        self.progress_label = tk.Label(status_frame, text="0/0", font=('微软雅黑', 10), fg='blue')
        self.progress_label.pack(side=tk.RIGHT)

        self.progress_bar = ttk.Progressbar(main_frame, length=100, mode='determinate')
        self.progress_bar.pack(fill=tk.X, pady=(5,0))

        # 底部按钮 - 路径标签占满剩余空间
        bottom_frame = tk.Frame(main_frame)
        bottom_frame.pack(fill=tk.X, pady=(10,0))

        self.refresh_btn = tk.Button(bottom_frame, text="", command=self.load_messages,
                                    font=('微软雅黑', 9), bg='#FFC107')
        self.refresh_btn.pack(side=tk.LEFT, padx=(0,5))

        self.choose_file_btn = tk.Button(bottom_frame, text="", command=self.choose_message_file,
                                        font=('微软雅黑', 9), bg='#2196F3', fg='white')
        self.choose_file_btn.pack(side=tk.LEFT, padx=(0,5))

        self.reset_config_btn = tk.Button(bottom_frame, text="", command=self.reset_config,
                                        font=('微软雅黑', 9), bg='#9E9E9E', fg='white')
        self.reset_config_btn.pack(side=tk.LEFT, padx=(0,5))

        # 右侧路径标签 - 使用 side=LEFT + fill=tk.X + expand=True 占满剩余空间
        self.file_path_label = tk.Label(bottom_frame, text="", font=('微软雅黑', 8), 
                                        fg='gray', cursor='hand2', anchor='w',
                                        wraplength=0)  # wraplength=0 允许自动换行
        self.file_path_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 5))

        # 绑定鼠标悬停事件
        self.file_path_label.bind('<Enter>', self.on_label_enter)
        self.file_path_label.bind('<Leave>', self.on_label_leave)
    
    def on_label_enter(self, event):
        """鼠标进入标签时显示下划线"""
        if self.file_path_label.cget('fg') == 'blue':
            self.file_path_label.config(font=('微软雅黑', 8, 'underline'))
    
    def on_label_leave(self, event):
        """鼠标离开标签时取消下划线"""
        self.file_path_label.config(font=('微软雅黑', 8))
    
    def update_ui_language(self):
        """更新所有UI文字为当前语言"""
        t = self.text
        # 标题栏
        self.root.title(t['app_title'])
        self.title_label.config(text=t['app_title'])
        # 预览框
        self.preview_frame.config(text=t['msg_list'])
        # 消息数量
        self.msg_count_label.config(text=t['total_msgs'].format(len(self.messages)))
        # 模式标签（稍后调用update_mode_label）
        # 控制面板
        self.control_frame.config(text=t['control_panel'])
        self.send_count_label.config(text=t['send_count'])
        self.location_btn.config(text=t['locate_btn'])
        self.location_display_label.config(text=t['not_located'] if self.target_input_pos is None else f"📍 {self.target_window_title[:20]}")
        self.delay_label.config(text=t['delay_label'])
        self.sec1_label.config(text=t['seconds'])
        self.interval_label.config(text=t['interval_label'])
        self.sec2_label.config(text=t['seconds'])
        self.auto_send_check.config(text=t['auto_send'])
        self.loop_check.config(text=t['loop_mode'])
        self.random_check.config(text=t['random_mode'])
        self.send_hotkey_label.config(text=t['send_hotkey'])
        self.start_btn.config(text=t['start_btn'])
        self.stop_btn.config(text=t['stop_btn'])
        self.status_label.config(text=t['status_ready'])
        self.refresh_btn.config(text=t['refresh_btn'])
        self.choose_file_btn.config(text=t['choose_file_btn'])
        self.reset_config_btn.config(text=t['reset_config_btn'])
        # 更新文件标签
        self.update_file_label()
        # 更新模式标签
        self.update_mode_label()
        # 更新键盘显示
        self.update_key_display()
    
    def update_file_label(self):
        """更新右下角的文件路径标签"""
        if self.using_default_messages:
            default_text = self.text.get('default_content', '默认文本')
            self.file_path_label.config(text=f"📄 {default_text}", fg='gray')
            self.file_path_label.unbind('<Button-1>')
        else:
            path = self.config.get('message_file', '')
            if os.path.exists(path):
                # 路径左对齐显示，自动换行
                self.file_path_label.config(text=f"📄 {path}", fg='blue', cursor='hand2', anchor='w')
                self.file_path_label.unbind('<Button-1>')
                self.file_path_label.bind('<Button-1>', lambda e: self.open_file_location(path))
            else:
                self.file_path_label.config(text=f"📄 {path} ({self.text.get('file_not_exist', '文件不存在')})", 
                                            fg='red', anchor='w')
                self.file_path_label.unbind('<Button-1>')

    def truncate_path(self, path, max_width=55):
        """截断路径，从开头显示，如果太长末尾显示..."""
        # 获取标签可用宽度（根据窗口宽度调整）
        # 使用固定最大字符数，简单有效
        if len(path) <= max_width:
            return path
        else:
            return path[:max_width] + "..."
    
    def open_file_location(self, file_path):
        """在资源管理器中打开并选中文件（仅Windows）"""
        if not os.path.exists(file_path):
            return
        if os.name == 'nt':
            try:
                # 使用列表参数避免 shell 解析问题
                subprocess.Popen(['explorer', '/select,', os.path.normpath(file_path)])
            except Exception as e:
                messagebox.showerror("错误", f"无法打开文件位置: {e}")
        else:
            # macOS/Linux 简易处理：打开所在目录
            try:
                import platform
                if platform.system() == 'Darwin':
                    subprocess.Popen(['open', os.path.dirname(file_path)])
                else:
                    subprocess.Popen(['xdg-open', os.path.dirname(file_path)])
            except:
                pass
    
    def update_mode_label(self):
        if self.random_var.get():
            self.mode_label.config(text=self.text['mode_random'], fg='#FF6F00')
        else:
            self.mode_label.config(text=self.text['mode_seq'], fg='blue')
    
    # ==================== 设置界面 ====================
    def open_settings(self):
        if self.settings_open:
            return
        
        self.settings_open = True
        self.unregister_global_hotkeys()
        
        settings_window = tk.Toplevel(self.root)
        settings_window.title(self.text['settings_title'])
        settings_window.geometry("700x600")
        settings_window.resizable(False, False)
        settings_window.transient(self.root)
        settings_window.grab_set()
        self.settings_window = settings_window
        
        def on_settings_close():
            self.settings_open = False
            self.settings_window = None
            for child in settings_window.winfo_children():
                try:
                    child.destroy()
                except:
                    pass
            if KEYBOARD_AVAILABLE:
                self.register_global_hotkeys()
            settings_window.destroy()
        
        settings_window.protocol("WM_DELETE_WINDOW", on_settings_close)
        
        # 标题
        tk.Label(settings_window, text=self.text['settings_title'],
                 font=('微软雅黑', 16, 'bold'), fg='#2196F3').pack(pady=20)
        
        # ----- 语言设置 -----
        lang_frame = tk.LabelFrame(settings_window, text=self.text['lang_label'],
                                   font=('微软雅黑', 11, 'bold'))
        lang_frame.pack(fill=tk.X, padx=30, pady=10)
        lang_inner = tk.Frame(lang_frame)
        lang_inner.pack(fill=tk.X, padx=15, pady=15)
        
        # 语言下拉框（显示双语）
        tk.Label(lang_inner, text=self.text['lang_label'] + "：", font=('微软雅黑', 10)).pack(side=tk.LEFT)
        self.lang_var = tk.StringVar(value=self.lang)
        # 显示用列表
        lang_display = ['中文', 'English']
        lang_combo = ttk.Combobox(lang_inner, values=lang_display,
                                  width=10, state='readonly', font=('微软雅黑', 10))
        # 设置当前显示
        if self.lang == 'zh':
            lang_combo.set('中文')
        else:
            lang_combo.set('English')
        lang_combo.pack(side=tk.LEFT, padx=15)
        
        def on_lang_select(event):
            selected = lang_combo.get()
            if selected == '中文':
                self.lang = 'zh'
            else:
                self.lang = 'en'
            self.text = LANG[self.lang]
            # 更新主界面UI（文字）
            self.update_ui_language()
            # 更新设置窗口标题
            if self.settings_window and self.settings_window.winfo_exists():
                self.settings_window.title(self.text['settings_title'])
            # 根据是否使用默认消息决定是否重载消息
            if self.using_default_messages:
                # 当前使用默认消息，直接切换内嵌消息列表
                self.load_messages()  # 内部使用self.lang
            else:
                # 已选择自定义文件，仅刷新界面文字，不改变消息内容
                # 但可能需要重新读取文件（如果用户切换语言后想加载对应语言的文件？不，我们保持文件不变）
                # 这里不重载消息，只更新文件标签
                self.update_file_label()
            self.update_status(self.text['lang_switched'].format(self.text['lang_zh'] if self.lang=='zh' else self.text['lang_en']), 'green')
        lang_combo.bind('<<ComboboxSelected>>', on_lang_select)
        
        # ----- 开始快捷键 -----
        start_frame = tk.LabelFrame(settings_window, text=self.text['start_hotkey_label'],
                                    font=('微软雅黑', 11, 'bold'))
        start_frame.pack(fill=tk.X, padx=30, pady=10)
        start_inner = tk.Frame(start_frame)
        start_inner.pack(fill=tk.X, padx=15, pady=10)
        tk.Label(start_inner, text=self.text['hotkey_label'], font=('微软雅黑', 10)).pack(side=tk.LEFT)
        self.start_key_var = tk.StringVar(value=self.global_hotkeys['start'])
        start_entry = tk.Entry(start_inner, textvariable=self.start_key_var,
                               width=20, font=('微软雅黑', 11), state='readonly',
                               readonlybackground='white')
        start_entry.pack(side=tk.LEFT, padx=10)
        tk.Button(start_inner, text=self.text['record_btn'],
                  command=lambda: self.record_hotkey(self.start_key_var, settings_window),
                  font=('微软雅黑', 9), bg='#4CAF50', fg='white', cursor='hand2',
                  padx=10).pack(side=tk.LEFT, padx=5)
        
        # ----- 停止快捷键 -----
        stop_frame = tk.LabelFrame(settings_window, text=self.text['stop_hotkey_label'],
                                   font=('微软雅黑', 11, 'bold'))
        stop_frame.pack(fill=tk.X, padx=30, pady=10)
        stop_inner = tk.Frame(stop_frame)
        stop_inner.pack(fill=tk.X, padx=15, pady=10)
        tk.Label(stop_inner, text=self.text['hotkey_label'], font=('微软雅黑', 10)).pack(side=tk.LEFT)
        self.stop_key_var = tk.StringVar(value=self.global_hotkeys['stop'])
        stop_entry = tk.Entry(stop_inner, textvariable=self.stop_key_var,
                              width=20, font=('微软雅黑', 11), state='readonly',
                              readonlybackground='white')
        stop_entry.pack(side=tk.LEFT, padx=10)
        tk.Button(stop_inner, text=self.text['record_btn'],
                  command=lambda: self.record_hotkey(self.stop_key_var, settings_window),
                  font=('微软雅黑', 9), bg='#4CAF50', fg='white', cursor='hand2',
                  padx=10).pack(side=tk.LEFT, padx=5)
        
        tk.Label(settings_window, text=self.text['hotkey_tip'],
                 font=('微软雅黑', 9), fg='gray', wraplength=550).pack(pady=10)
        
        # 按钮
        btn_frame = tk.Frame(settings_window)
        btn_frame.pack(pady=15)
        tk.Button(btn_frame, text=self.text['reset_hotkeys_btn'],
                  command=lambda: self.reset_hotkeys(self.start_key_var, self.stop_key_var),
                  font=('微软雅黑', 10), bg='#FF9800', fg='white', cursor='hand2',
                  padx=20).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text=self.text['save_btn'],
                  command=lambda: self.save_hotkeys(self.start_key_var, self.stop_key_var, settings_window),
                  font=('微软雅黑', 10), bg='#4CAF50', fg='white', cursor='hand2',
                  padx=20).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text=self.text['cancel_btn'],
                  command=on_settings_close,
                  font=('微软雅黑', 10), bg='#9E9E9E', fg='white', cursor='hand2',
                  padx=20).pack(side=tk.LEFT, padx=10)
    
    def record_hotkey(self, key_var, settings_window):
        if not KEYBOARD_AVAILABLE:
            messagebox.showerror(self.text['error_title'], self.text['keyboard_error'])
            return
        
        record_window = tk.Toplevel(settings_window)
        record_window.title(self.text['record_hint'])
        record_window.geometry("400x200")
        record_window.resizable(False, False)
        record_window.transient(settings_window)
        record_window.grab_set()
        
        label = tk.Label(record_window, text=self.text['record_hint'],
                         font=('微软雅黑', 14, 'bold'), fg='#2196F3')
        label.pack(expand=True, pady=30)
        
        pressed_keys = []
        hook_handlers = []
        recording_finished = False
        
        def on_key_event(e):
            nonlocal pressed_keys
            try:
                if recording_finished or not record_window.winfo_exists():
                    return
                if e.event_type == keyboard.KEY_DOWN:
                    key_name = e.name
                    if key_name in ['ctrl', 'shift', 'alt', 'win']:
                        if key_name not in pressed_keys:
                            pressed_keys.append(key_name)
                    elif len(key_name) == 1 and key_name.isalnum():
                        if key_name not in pressed_keys:
                            pressed_keys.append(key_name)
                    elif key_name in ['enter', 'space', 'tab', 'escape']:
                        if key_name not in pressed_keys:
                            pressed_keys.append(key_name)
                    if pressed_keys and record_window.winfo_exists():
                        label.config(text=self.text['record_keys'].format(' + '.join(pressed_keys)), fg='green')
                        if len(pressed_keys) >= 3:
                            record_window.after(200, finish_recording)
            except:
                pass
        
        def finish_recording():
            nonlocal recording_finished
            if recording_finished:
                return
            recording_finished = True
            try:
                for handler in hook_handlers:
                    try:
                        keyboard.unhook(handler)
                    except:
                        pass
                hook_handlers.clear()
                if not record_window.winfo_exists():
                    return
                if pressed_keys:
                    modifiers = ['ctrl', 'shift', 'alt', 'win']
                    sorted_keys = []
                    for m in modifiers:
                        if m in pressed_keys:
                            sorted_keys.append(m)
                    for k in pressed_keys:
                        if k not in modifiers:
                            sorted_keys.append(k)
                    hotkey = '+'.join(sorted_keys)
                    key_var.set(hotkey)
                    label.config(text=self.text['record_done'].format(hotkey), fg='green')
                else:
                    label.config(text=self.text['record_none'], fg='red')
                record_window.after(1500, lambda: record_window.destroy() if record_window.winfo_exists() else None)
            except:
                pass
        
        try:
            handler = keyboard.hook(on_key_event)
            hook_handlers = [handler]
        except:
            hook_handlers = []
        
        def auto_finish():
            try:
                if record_window.winfo_exists():
                    finish_recording()
            except:
                pass
        record_window.after(3000, auto_finish)
        
        def on_record_window_close():
            nonlocal recording_finished
            recording_finished = True
            for handler in hook_handlers:
                try:
                    keyboard.unhook(handler)
                except:
                    pass
            hook_handlers.clear()
            record_window.destroy()
        record_window.protocol("WM_DELETE_WINDOW", on_record_window_close)
    
    def reset_hotkeys(self, start_key_var, stop_key_var):
        """设置界面 - 仅重置全局快捷键"""
        if messagebox.askyesno(self.text['info_title'], self.text['reset_hotkey_confirm']):
            start_key_var.set('ctrl+alt+1')
            stop_key_var.set('ctrl+alt+2')
    
    def save_hotkeys(self, start_key_var, stop_key_var, settings_window):
        start_key = start_key_var.get().strip()
        stop_key = stop_key_var.get().strip()
        if not start_key or not stop_key:
            messagebox.showwarning(self.text['warning_title'], self.text['hotkey_empty'])
            return
        self.global_hotkeys['start'] = start_key
        self.global_hotkeys['stop'] = stop_key
        self.save_config()
        if KEYBOARD_AVAILABLE:
            self.register_global_hotkeys()
        messagebox.showinfo(self.text['info_title'], self.text['save_success'])
        self.settings_open = False
        self.settings_window = None
        settings_window.destroy()
    
    # ==================== 其他功能 ====================
    def locate_input_box(self):
        if not WIN32_AVAILABLE:
            messagebox.showerror(self.text['error_title'], self.text['locate_win32_error'])
            return
        try:
            msg_box = tk.Toplevel(self.root)
            msg_box.title(self.text['info_title'])
            msg_box.geometry("400x150")
            msg_box.transient(self.root)
            msg_box.grab_set()
            tk.Label(msg_box, text=self.text['locate_tip'],
                     font=('微软雅黑', 11), fg='#2196F3').pack(expand=True, pady=20)
            tk.Button(msg_box, text="知道了", command=msg_box.destroy,
                      font=('微软雅黑', 10)).pack(pady=10)
            msg_box.after(3000, lambda: msg_box.destroy() if msg_box.winfo_exists() else None)
            self.root.wait_window(msg_box)
            
            self.update_status(self.text['locate_countdown'], 'orange')
            countdown_window = tk.Toplevel(self.root)
            countdown_window.title("Countdown")
            countdown_window.geometry("300x150")
            countdown_window.resizable(False, False)
            countdown_window.transient(self.root)
            countdown_window.grab_set()
            countdown_label = tk.Label(countdown_window, text="5", font=('微软雅黑', 48, 'bold'), fg='#2196F3')
            countdown_label.pack(expand=True, pady=20)
            tk.Label(countdown_window, text="请将鼠标移动到目标窗口上", font=('微软雅黑', 12), fg='gray').pack()
            for i in range(5,0,-1):
                if not countdown_window.winfo_exists():
                    return
                countdown_label.config(text=str(i))
                countdown_window.update()
                time.sleep(1)
            if countdown_window.winfo_exists():
                countdown_window.destroy()
            
            cursor_pos = pyautogui.position()
            hwnd = win32gui.WindowFromPoint((cursor_pos.x, cursor_pos.y))
            if not hwnd:
                messagebox.showwarning(self.text['warning_title'], self.text['locate_no_window'])
                return
            window_title = win32gui.GetWindowText(hwnd)
            if not window_title:
                messagebox.showwarning(self.text['warning_title'], self.text['locate_no_title'])
                return
            self.target_window_handle = hwnd
            self.target_window_title = window_title
            self.update_status(self.text['locate_searching'].format(window_title), 'orange')
            
            def enum_child_callback(hwnd_child, lparam):
                class_name = win32gui.GetClassName(hwnd_child)
                if class_name in ['Edit', 'RichEdit20W', 'RichEdit50W', 'TextBox', 'Scintilla']:
                    if win32gui.IsWindowVisible(hwnd_child):
                        rect = win32gui.GetWindowRect(hwnd_child)
                        if rect[2] > rect[0] and rect[3] > rect[1]:
                            lparam.append(hwnd_child)
                return True
            child_handles = []
            win32gui.EnumChildWindows(hwnd, enum_child_callback, child_handles)
            if child_handles:
                input_hwnd = child_handles[0]
                rect = win32gui.GetWindowRect(input_hwnd)
                center_x = (rect[0] + rect[2]) // 2
                center_y = (rect[1] + rect[3]) // 2
                self.target_input_pos = (center_x, center_y)
                self.location_display_label.config(text=f"📍 {window_title[:20]}", fg='green')
                self.update_status(self.text['locate_found'].format(window_title), 'green')
            else:
                msg_box2 = tk.Toplevel(self.root)
                msg_box2.title(self.text['info_title'])
                msg_box2.geometry("450x160")
                msg_box2.transient(self.root)
                msg_box2.grab_set()
                tk.Label(msg_box2, text=self.text['locate_not_found'].format(window_title),
                         font=('微软雅黑', 10), fg='#FF9800').pack(expand=True, pady=15)
                tk.Button(msg_box2, text="知道了", command=msg_box2.destroy,
                          font=('微软雅黑', 10)).pack(pady=10)
                msg_box2.after(3000, lambda: msg_box2.destroy() if msg_box2.winfo_exists() else None)
                self.root.wait_window(msg_box2)
                
                self.update_status(self.text['locate_manual'], 'orange')
                countdown_window2 = tk.Toplevel(self.root)
                countdown_window2.title("Countdown")
                countdown_window2.geometry("300x150")
                countdown_window2.resizable(False, False)
                countdown_window2.transient(self.root)
                countdown_window2.grab_set()
                countdown_label2 = tk.Label(countdown_window2, text="5", font=('微软雅黑', 48, 'bold'), fg='#FF9800')
                countdown_label2.pack(expand=True, pady=20)
                tk.Label(countdown_window2, text="请将鼠标移动到输入框上", font=('微软雅黑', 12), fg='gray').pack()
                for i in range(5,0,-1):
                    if not countdown_window2.winfo_exists():
                        return
                    countdown_label2.config(text=str(i))
                    countdown_window2.update()
                    time.sleep(1)
                if countdown_window2.winfo_exists():
                    countdown_window2.destroy()
                cursor_pos2 = pyautogui.position()
                self.target_input_pos = (cursor_pos2.x, cursor_pos2.y)
                self.location_display_label.config(text=f"📍 {window_title[:20]} (手动)", fg='green')
                self.update_status(self.text['locate_manual_done'].format(cursor_pos2.x, cursor_pos2.y), 'green')
        except Exception as e:
            messagebox.showerror(self.text['error_title'], self.text['locate_fail'].format(str(e)))
    
    def focus_target_input(self):
        if self.target_input_pos:
            try:
                if self.target_window_handle and WIN32_AVAILABLE:
                    try:
                        win32gui.ShowWindow(self.target_window_handle, win32con.SW_RESTORE)
                        win32gui.SetForegroundWindow(self.target_window_handle)
                        time.sleep(0.2)
                    except:
                        pass
                x, y = self.target_input_pos
                pyautogui.click(x, y)
                time.sleep(0.15)
                return True
            except:
                return False
        return False
    
    def on_loop_toggle(self):
        self.save_config()
        self.update_mode_label()
    
    def on_random_toggle(self):
        self.save_config()
        self.update_mode_label()
    
    def on_modifier_selected(self, event):
        if self.modifier_var.get() == '其他':
            self.modifier_custom_entry.pack(side=tk.LEFT, padx=(2,0))
            self.modifier_custom_entry.delete(0, tk.END)
            self.modifier_custom_entry.focus_set()
            self.modifier_custom_entry.bind('<KeyRelease>', self.on_key_changed)
        else:
            self.modifier_custom_entry.pack_forget()
            self.update_key_display()
            self.save_config()
    
    def on_main_key_selected(self, event):
        if self.main_key_var.get() == '其他':
            self.main_key_custom_entry.pack(side=tk.LEFT, padx=(2,0))
            self.main_key_custom_entry.delete(0, tk.END)
            self.main_key_custom_entry.focus_set()
            self.main_key_custom_entry.bind('<KeyRelease>', self.on_key_changed)
        else:
            self.main_key_custom_entry.pack_forget()
            self.update_key_display()
            self.save_config()
    
    def on_key_changed(self, event=None):
        if self.modifier_custom_entry.winfo_ismapped():
            modifier_text = self.modifier_custom_entry.get().strip()
            if modifier_text:
                self.modifier_var.set(modifier_text)
            else:
                self.modifier_var.set('其他')
        if self.main_key_custom_entry.winfo_ismapped():
            main_key_text = self.main_key_custom_entry.get().strip()
            if main_key_text:
                self.main_key_var.set(main_key_text)
            else:
                self.main_key_var.set('其他')
        self.update_key_display()
        self.save_config()
    
    def update_key_display(self):
        modifier = self.modifier_var.get().strip()
        main_key = self.main_key_var.get().strip()
        if self.modifier_custom_entry.winfo_ismapped():
            custom_val = self.modifier_custom_entry.get().strip()
            if custom_val:
                modifier = custom_val
            elif modifier == '其他':
                modifier = ''
        if self.main_key_custom_entry.winfo_ismapped():
            custom_val = self.main_key_custom_entry.get().strip()
            if custom_val:
                main_key = custom_val
            elif main_key == '其他':
                main_key = ''
        if modifier == '其他':
            modifier = ''
        if main_key == '其他':
            main_key = ''
        if not modifier or modifier == '无':
            display = f"🔑 {main_key}" if main_key else "🔑 （请设置）"
        else:
            display = f"🔑 {modifier}+{main_key}" if main_key else f"🔑 {modifier}+（请设置）"
        self.key_display_label.config(text=display)
    
    def get_send_key_combination(self):
        modifier = self.modifier_var.get().strip()
        main_key = self.main_key_var.get().strip()
        if self.modifier_custom_entry.winfo_ismapped():
            custom_val = self.modifier_custom_entry.get().strip()
            if custom_val:
                modifier = custom_val
            elif modifier == '其他':
                modifier = ''
        if self.main_key_custom_entry.winfo_ismapped():
            custom_val = self.main_key_custom_entry.get().strip()
            if custom_val:
                main_key = custom_val
            elif main_key == '其他':
                main_key = ''
        if modifier == '其他':
            modifier = ''
        if main_key == '其他':
            main_key = ''
        if not modifier or modifier == '无':
            return main_key if main_key else None
        else:
            return (modifier.lower(), main_key) if main_key else None
    
    def choose_message_file(self):
        current_file = self.config.get('message_file', '')
        initial_dir = os.path.dirname(current_file)
        if not initial_dir or not os.path.exists(initial_dir):
            initial_dir = os.getcwd()
        file_path = filedialog.askopenfilename(title="选择消息文件",
                                               initialdir=initial_dir,
                                               filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")])
        if file_path:
            abs_path = os.path.abspath(file_path).replace('\\', '/')
            self.config['message_file'] = abs_path
            self.save_config()
            # 加载消息，会设置 using_default_messages = False
            self.load_messages()
            self.update_status(self.text['file_switched'].format(os.path.basename(abs_path)), 'green')
    
    def toggle_topmost(self):
        if self.topmost_var.get():
            self.root.attributes('-topmost', False)
            self.topmost_var.set(False)
            self.topmost_btn.config(bg='#FFC107', text='📌 置顶', fg='black')
        else:
            self.root.attributes('-topmost', True)
            self.topmost_var.set(True)
            self.topmost_btn.config(bg='#4CAF50', text='📌 已置顶', fg='white')
        self.save_config()
    
    def minimize_window(self):
        self.root.iconify()
    
    def load_messages(self):
        """加载消息，优先读取外部文件，若不存在则使用内嵌默认消息"""
        file_path = self.config.get('message_file', '').strip()
        use_default = False

        # 判断是否应该使用默认消息
        if not file_path or file_path in ('messages_ZH.txt', 'messages_EN.txt'):
            use_default = True
        elif not os.path.exists(file_path):
            messagebox.showwarning(self.text['warning_title'],
                                   f"文件 {file_path} 不存在，将使用默认消息。")
            use_default = True
        else:
            # 尝试读取文件
            self.messages = []
            encodings = ['gbk', 'utf-8', 'gb2312', 'utf-8-sig']
            for encoding in encodings:
                try:
                    with open(file_path, 'r', encoding=encoding) as f:
                        for line in f:
                            line = line.strip()
                            if line and not line.startswith('#'):
                                self.messages.append(line)
                    break
                except:
                    continue
            if not self.messages:
                messagebox.showinfo(self.text['info_title'], "消息文件为空，已加载默认消息。")
                use_default = True
            else:
                use_default = False

        if use_default:
            self.using_default_messages = True
            if self.lang == 'zh':
                self.messages = self.default_msgs_zh.copy()
            else:
                self.messages = self.default_msgs_en.copy()
        else:
            self.using_default_messages = False

        # 更新UI
        self.message_text.config(state='normal')
        self.message_text.delete('1.0', tk.END)
        if self.messages:
            for i, msg in enumerate(self.messages, 1):
                self.message_text.insert(tk.END, f"{i}. {msg}\n")
        else:
            self.message_text.insert(tk.END, self.text['no_messages'].format(file_path))
        self.message_text.config(state='disabled')
        self.msg_count_label.config(text=self.text['total_msgs'].format(len(self.messages)))
        self.update_mode_label()
        self.update_status(self.text['total_msgs'].format(len(self.messages)), 'green')
        self.update_file_label()
    
    def create_sample_file(self):
        """保留此函数但不自动调用，仅供用户手动创建示例文件（如通过菜单）"""
        pass
    
    def reset_config(self):
        """主界面 - 重置除全局快捷键外的所有配置"""
        if messagebox.askyesno(self.text['info_title'], self.text['reset_confirm']):
            # 删除配置文件，重新加载默认配置（但不覆盖全局快捷键）
            if os.path.exists(self.config_file):
                os.remove(self.config_file)
            # 加载默认配置（不包括全局快捷键）
            self.config = self.load_config()
            # 但保留全局快捷键不变
            self.config['global_hotkey_start'] = self.global_hotkeys['start']
            self.config['global_hotkey_stop'] = self.global_hotkeys['stop']
            # 语言也保留
            self.config['language'] = self.lang
            
            self.delay_var.set(str(self.config.get('pre_delay', 3)))
            self.interval_var.set(str(self.config.get('msg_interval', 1.0)))
            self.enter_var.set(self.config.get('send_enter', True))
            self.random_var.set(self.config.get('random_mode', False))
            self.auto_loop_var.set(self.config.get('loop_mode', True))
            
            self.modifier_var.set('无')
            self.main_key_var.set('Enter')
            self.modifier_custom_entry.pack_forget()
            self.modifier_custom_entry.delete(0, tk.END)
            self.main_key_custom_entry.pack_forget()
            self.main_key_custom_entry.delete(0, tk.END)
            
            # 重置消息文件为空（触发默认消息）
            self.config['message_file'] = ''
            self.save_config()
            
            self.target_window_handle = None
            self.target_input_pos = None
            self.target_window_title = "未定位"
            self.location_display_label.config(text=self.text['not_located'], fg='gray')
            
            self.update_key_display()
            self.load_messages()   # 会使用默认消息
            self.update_status(self.text['reset_success'], 'green')
            messagebox.showinfo(self.text['info_title'], self.text['reset_success'])
    
    def update_status(self, text, color='green'):
        self.status_label.config(text=text, fg=color)
        self.root.update()
    
    def update_progress(self, current, total):
        self.progress_label.config(text=f"{current}/{total}")
        if total > 0:
            progress = (current / total) * 100
            self.progress_bar['value'] = progress
        self.root.update()
    
    def press_send_key(self):
        combo = self.get_send_key_combination()
        if not combo:
            return
        if isinstance(combo, tuple):
            modifier, main_key = combo
            if modifier and main_key:
                pyautogui.hotkey(modifier, main_key)
        else:
            if combo:
                pyautogui.press(combo)
    
    def start_sending(self):
        if self.is_sending:
            return
        if not self.messages:
            messagebox.showwarning(self.text['warning_title'], self.text['no_messages_warn'])
            return
        try:
            total_count = int(self.count_var.get())
            if total_count < 1:
                messagebox.showwarning(self.text['warning_title'], self.text['invalid_count'])
                return
        except ValueError:
            messagebox.showerror(self.text['error_title'], self.text['invalid_number'])
            return
        try:
            pre_delay = float(self.delay_var.get())
            msg_interval = float(self.interval_var.get())
        except ValueError:
            messagebox.showerror(self.text['error_title'], self.text['invalid_delay'])
            return
        
        loop_mode = self.auto_loop_var.get()
        total_needed = total_count
        msg_available = len(self.messages)
        if not loop_mode and total_needed > msg_available:
            reply = messagebox.askyesno(
                self.text['send_warning'],
                self.text['send_warning_text'].format(msg_available, total_needed, msg_available, msg_available)
            )
            if not reply:
                return
            total_count = msg_available
        
        self.save_config()
        self.is_sending = True
        self.start_btn.config(state='disabled')
        self.stop_btn.config(state='normal')
        self.progress_bar['value'] = 0
        thread = threading.Thread(target=self.send_thread,
                                 args=(total_count, pre_delay, msg_interval, total_needed))
        thread.daemon = True
        thread.start()
    
    def get_next_message(self, index):
        if self.random_var.get():
            return random.choice(self.messages), random.randint(0, len(self.messages)-1)
        else:
            return self.messages[index % len(self.messages)], index % len(self.messages)
    
    def send_thread(self, total_count, pre_delay, msg_interval, original_total):
        try:
            if self.target_input_pos:
                self.focus_target_input()
            
            self.update_status(f"⏳ 倒计时 {pre_delay} 秒，请将光标定位到输入框...", 'orange')
            for i in range(int(pre_delay), 0, -1):
                if not self.is_sending:
                    return
                self.update_status(f"⏳ 倒计时 {i} 秒...", 'orange')
                time.sleep(1)
            
            mode_text = self.text['mode_random'] if self.random_var.get() else self.text['mode_seq']
            loop_text = self.text['loop_mode'] if self.auto_loop_var.get() else self.text['mode_seq']
            combo = self.get_send_key_combination()
            if isinstance(combo, tuple):
                key_text = f"{combo[0]}+{combo[1]}"
            else:
                key_text = combo if combo else '无'
            self.update_status(self.text['start_sending'].format(mode_text, loop_text, key_text), 'blue')
            
            sent_count = 0
            index = 0
            while sent_count < total_count and self.is_sending:
                if self.target_input_pos:
                    self.focus_target_input()
                if self.random_var.get():
                    msg, _ = self.get_next_message(0)
                    display_info = "🎲 随机"
                else:
                    msg, index = self.get_next_message(index)
                    display_info = f"行{index+1}"
                    index += 1
                sent_count += 1
                try:
                    pyperclip.copy(msg)
                    time.sleep(0.05)
                    pyautogui.hotkey('ctrl', 'v')
                    time.sleep(0.05)
                    self.press_send_key()
                    self.update_status(self.text['send_success'].format(sent_count, total_count, display_info), 'green')
                    self.update_progress(sent_count, total_count)
                except Exception as e:
                    self.update_status(self.text['send_fail'].format(str(e)), 'red')
                    break
                if sent_count < total_count:
                    time.sleep(msg_interval)
            
            if self.is_sending:
                if sent_count < original_total:
                    not_executed = original_total - sent_count
                    self.update_status(self.text['send_complete'].format(sent_count), 'green')
                    self.update_progress(total_count, total_count)
                    messagebox.showwarning(
                        self.text['send_warning'],
                        f"{self.text['send_complete'].format(sent_count)}\n"
                        f"未启用循环模式，有 {not_executed} 次未执行\n"
                        f"模式: {mode_text}"
                    )
                else:
                    self.update_status(self.text['send_complete'].format(sent_count), 'green')
                    self.update_progress(total_count, total_count)
                    messagebox.showinfo(
                        self.text['send_finished'],
                        f"{self.text['send_complete'].format(sent_count)}\n"
                        f"模式: {mode_text}"
                    )
            else:
                self.update_status(self.text['send_stopped'].format(sent_count), 'orange')
        except Exception as e:
            self.update_status(self.text['send_fail'].format(str(e)), 'red')
            messagebox.showerror(self.text['error_title'], f"发送过程中发生错误：\n{str(e)}")
        finally:
            self.finish_sending()
    
    def stop_sending(self):
        self.is_sending = False
        self.update_status(self.text['send_stopped'].format(0), 'orange')
        self.stop_btn.config(state='disabled')
    
    def finish_sending(self):
        self.is_sending = False
        self.start_btn.config(state='normal')
        self.stop_btn.config(state='disabled')
    
    def on_closing(self):
        try:
            if KEYBOARD_AVAILABLE:
                keyboard.unhook_all_hotkeys()
        except:
            pass
        if self.is_sending:
            if not messagebox.askyesno(self.text['info_title'], self.text['closing_confirm']):
                return
            self.is_sending = False
        self.save_config()
        self.root.destroy()

def main():
    try:
        import pyautogui
        import pyperclip
    except ImportError as e:
        print(f"❌ 缺少依赖包: {e}")
        print("\n请运行以下命令安装：")
        print("  pip install pyautogui pyperclip")
        input("\n按任意键退出...")
        return
    
    if not KEYBOARD_AVAILABLE:
        print("⚠️ keyboard 未安装，全局快捷键功能不可用")
        print("   请运行: pip install keyboard")
    if not WIN32_AVAILABLE:
        print("⚠️ pywin32 未安装，窗口定位功能不可用")
        print("   请运行: pip install pywin32")
    
    root = tk.Tk()
    app = MessageSenderApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()




    