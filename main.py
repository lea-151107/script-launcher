#!/usr/bin/env python3
"""
ボタンランチャー - JSON設定ファイルでボタンを管理するGUIアプリケーション
"""

import json
import subprocess
import threading
import os
import sys
from typing import Dict, List, Optional, Any
import tkinter as tk
from tkinter import messagebox


class ButtonConfig:
    """ボタン設定を保持するクラス"""

    def __init__(self, config: Dict[str, Any]):
        self.id: str = config.get("id", "")
        self.name: str = config.get("name", "")
        self.row: int = config.get("row", 0)
        self.column: int = config.get("column", 0)
        self.script: str = config.get("script", "")
        self.args: List[str] = config.get("args", [])
        self.enabled: bool = config.get("enabled", True)
        self.hidden: bool = config.get("hidden", False)
        self.execution_mode: str = config.get("execution_mode", "background")
        self.on_click: Dict[str, Any] = config.get("on_click", {})
        self.on_other_click: Dict[str, Any] = config.get("on_other_click", {})


class ButtonManager:
    """ボタンの管理とイベント処理を行うクラス"""

    def __init__(self, root: tk.Tk, frame: tk.Frame):
        self.root = root
        self.frame = frame
        self.buttons: Dict[str, tk.Button] = {}
        self.button_configs: Dict[str, ButtonConfig] = {}
        self.button_widgets: Dict[str, tk.Widget] = {}

    def create_button(self, config: ButtonConfig) -> Optional[tk.Button]:
        """ボタンを作成して配置する"""
        button = tk.Button(
            self.frame,
            text=config.name,
            command=lambda: self.handle_click(config.id),
            state=tk.NORMAL if config.enabled else tk.DISABLED
        )
        button.grid(row=config.row, column=config.column, sticky="nsew", padx=5, pady=5)
        self.buttons[config.id] = button
        self.button_widgets[config.id] = button
        
        # 非表示のボタンは初期状態で隠す
        if config.hidden:
            button.grid_remove()
        
        return button

    def update_button_state(self, button_id: str, enabled: Optional[bool] = None) -> None:
        """ボタンの有効/無効状態を更新する"""
        if button_id in self.buttons:
            if enabled is not None:
                self.buttons[button_id].config(state=tk.NORMAL if enabled else tk.DISABLED)
                if button_id in self.button_configs:
                    self.button_configs[button_id].enabled = enabled

    def update_button_visibility(self, button_id: str, visible: bool) -> None:
        """ボタンの表示/非表示を更新する"""
        if button_id in self.button_widgets:
            widget = self.button_widgets[button_id]
            if visible:
                widget.grid()
            else:
                widget.grid_remove()
            if button_id in self.button_configs:
                self.button_configs[button_id].hidden = not visible

    def update_button_name(self, button_id: str, name: str) -> None:
        """ボタンの表示名を更新する"""
        if button_id in self.buttons:
            self.buttons[button_id].config(text=name)
            if button_id in self.button_configs:
                self.button_configs[button_id].name = name

    def update_button_script(self, button_id: str, script: str, args: Optional[List[str]] = None) -> None:
        """ボタンのスクリプトを更新する"""
        if button_id in self.button_configs:
            self.button_configs[button_id].script = script
            if args is not None:
                self.button_configs[button_id].args = args

    def switch_button(self, source_id: str, target_id: str) -> None:
        """ボタンを切り替える（ソースを非表示、ターゲットを表示）"""
        self.update_button_visibility(source_id, False)
        self.update_button_visibility(target_id, True)

    def execute_script(self, script_path: str, args: List[str], mode: str,
                      on_complete: Optional[callable] = None) -> None:
        """Pythonスクリプトを実行する"""

        def run_script():
            try:
                cmd = [sys.executable, script_path] + args
                subprocess.run(cmd, check=True)
                # 完了コールバックを実行
                if on_complete:
                    self.root.after(0, on_complete)
            except subprocess.CalledProcessError as e:
                self.root.after(0, lambda: messagebox.showerror(
                    "エラー", f"スクリプト実行エラー:\n{e}"
                ))
                # エラー時も完了コールバックを実行
                if on_complete:
                    self.root.after(0, on_complete)
            except FileNotFoundError:
                self.root.after(0, lambda: messagebox.showerror(
                    "エラー", f"スクリプトが見つかりません:\n{script_path}"
                ))
                # エラー時も完了コールバックを実行
                if on_complete:
                    self.root.after(0, on_complete)
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror(
                    "エラー", f"予期しないエラー:\n{e}"
                ))
                # エラー時も完了コールバックを実行
                if on_complete:
                    self.root.after(0, on_complete)

        if mode == "background":
            thread = threading.Thread(target=run_script, daemon=True)
            thread.start()
        else:
            run_script()

    def process_events(self, events: Dict[str, Any]) -> None:
        """イベントを処理する"""
        # ボタンの有効/無効
        if "disable_buttons" in events:
            for btn_id in events["disable_buttons"]:
                self.update_button_state(btn_id, False)

        if "enable_buttons" in events:
            for btn_id in events["enable_buttons"]:
                self.update_button_state(btn_id, True)

        # ボタンの表示/非表示
        if "hide_buttons" in events:
            for btn_id in events["hide_buttons"]:
                self.update_button_visibility(btn_id, False)

        if "show_buttons" in events:
            for btn_id in events["show_buttons"]:
                self.update_button_visibility(btn_id, True)

        # ボタン名の変更
        if "change_name" in events:
            for btn_id, name in events["change_name"].items():
                self.update_button_name(btn_id, name)

        # スクリプトの変更
        if "change_script" in events:
            for btn_id, script_info in events["change_script"].items():
                if isinstance(script_info, str):
                    self.update_button_script(btn_id, script_info)
                elif isinstance(script_info, dict):
                    script = script_info.get("script", "")
                    args = script_info.get("args", [])
                    self.update_button_script(btn_id, script, args)

        # ボタンの切り替え
        if "change_button" in events:
            for source_id, target_id in events["change_button"].items():
                self.switch_button(source_id, target_id)

    def handle_click(self, button_id: str) -> None:
        """ボタンクリックイベントを処理する"""
        config = self.button_configs.get(button_id)
        if not config:
            return

        # 即座に実行するイベント
        immediate_events = config.on_click.copy()
        on_complete_events = immediate_events.pop("on_complete", {})

        # スクリプトを実行
        if config.script:
            # 完了コールバックを作成
            def on_complete():
                if on_complete_events:
                    self.process_events(on_complete_events)
            
            self.execute_script(config.script, config.args, config.execution_mode, on_complete)
        else:
            # スクリプトがない場合は即座に完了イベントを実行
            if on_complete_events:
                self.process_events(on_complete_events)

        # 即座に実行するイベントを処理
        self.process_events(immediate_events)

        # 他のボタンのon_other_clickイベントを処理
        for other_id, other_config in self.button_configs.items():
            if other_id != button_id and button_id in other_config.on_other_click:
                events = other_config.on_other_click[button_id]
                
                # 有効/無効
                if "enable" in events:
                    self.update_button_state(other_id, events["enable"])
                
                # 表示/非表示
                if "show" in events:
                    self.update_button_visibility(other_id, events["show"])
                
                # 名前変更
                if "change_name" in events:
                    self.update_button_name(other_id, events["change_name"])
                
                # スクリプト変更
                if "change_script" in events:
                    script_info = events["change_script"]
                    if isinstance(script_info, str):
                        self.update_button_script(other_id, script_info)
                    elif isinstance(script_info, dict):
                        script = script_info.get("script", "")
                        args = script_info.get("args", [])
                        self.update_button_script(other_id, script, args)
                
                # ボタン切り替え
                if "change_button" in events:
                    self.switch_button(other_id, events["change_button"])


class App:
    """メインアプリケーションクラス"""

    def __init__(self, config_path: str = "config.json"):
        self.config_path = config_path
        self.root = tk.Tk()
        self.config = self.load_config()
        self.button_manager = None
        self.setup_window()
        self.create_buttons()

    def load_config(self) -> Dict[str, Any]:
        """JSON設定ファイルを読み込む"""
        try:
            with open(self.config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            messagebox.showerror("エラー", f"設定ファイルが見つかりません:\n{self.config_path}")
            sys.exit(1)
        except json.JSONDecodeError as e:
            messagebox.showerror("エラー", f"設定ファイルのJSON形式が正しくありません:\n{e}")
            sys.exit(1)

    def setup_window(self) -> None:
        """ウィンドウを設定する"""
        window_config = self.config.get("window", {})
        
        self.root.title(window_config.get("title", "ボタンランチャー"))
        
        width = window_config.get("width", 800)
        height = window_config.get("height", 600)
        self.root.geometry(f"{width}x{height}")
        
        # レスポンシブ対応
        if window_config.get("responsive", True):
            self.root.grid_rowconfigure(0, weight=1)
            self.root.grid_columnconfigure(0, weight=1)

    def create_buttons(self) -> None:
        """ボタンを作成する"""
        frame = tk.Frame(self.root)
        frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        
        self.button_manager = ButtonManager(self.root, frame)
        
        buttons_config = self.config.get("buttons", [])
        
        # グリッドの最大行・列を計算してweightを設定
        max_row = 0
        max_col = 0
        for btn_config in buttons_config:
            max_row = max(max_row, btn_config.get("row", 0) + 1)
            max_col = max(max_col, btn_config.get("column", 0) + 1)
        
        for i in range(max_row):
            frame.grid_rowconfigure(i, weight=1)
        for i in range(max_col):
            frame.grid_columnconfigure(i, weight=1)
        
        # ボタンを作成
        for btn_config in buttons_config:
            config = ButtonConfig(btn_config)
            self.button_manager.button_configs[config.id] = config
            self.button_manager.create_button(config)

    def run(self) -> None:
        """アプリケーションを実行する"""
        self.root.mainloop()


def main():
    """メイン関数"""
    # コマンドライン引数で設定ファイルパスを指定可能
    config_path = sys.argv[1] if len(sys.argv) > 1 else "config.json"
    
    app = App(config_path)
    app.run()


if __name__ == "__main__":
    main()