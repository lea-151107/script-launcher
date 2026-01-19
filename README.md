# ボタンランチャー

JSON設定ファイルでボタンを管理するGUIアプリケーションです。ボタンをクリックしてPythonスクリプトを実行できます。

## 機能

- **JSON設定ファイルによるボタン管理**: ボタンの配置、スクリプト、イベントをJSONで設定
- **スクリプト実行**: バックグラウンド実行または同期実行を選択可能
- **引数付きスクリプト実行**: スクリプトに引数を渡して実行可能
- **ボタン制御**:
  - 有効/無効の切り替え
  - 表示/非表示の切り替え
  - ボタン名の動的変更
  - スクリプトの動的変更
  - ボタンの切り替え
- **レスポンシブ対応**: ウィンドウサイズ変更に対応
- **RaspberryPi対応**: 軽量なTkinterを使用

## インストール

Python 3.6以上が必要です。

```bash
# 依存パッケージのインストール（TkinterはPython標準に含まれています）
pip install -r requirements.txt
```

## 使い方

### 基本的な使い方

```bash
# デフォルトの設定ファイル（config.json）を使用して起動
python main.py

# 別の設定ファイルを指定して起動
python main.py custom_config.json
```

### 設定ファイルの構造

```json
{
  "window": {
    "title": "ウィンドウタイトル",
    "responsive": true,
    "width": 800,
    "height": 600
  },
  "buttons": [
    {
      "id": "button_id",
      "name": "ボタン名",
      "row": 0,
      "column": 0,
      "script": "scripts/script.py",
      "args": ["--arg1", "value1"],
      "enabled": true,
      "hidden": false,
      "execution_mode": "background",
      "on_click": {
        "disable_buttons": ["id1", "id2"],
        "enable_buttons": ["id3"],
        "hide_buttons": ["id1"],
        "show_buttons": ["id3"],
        "change_name": {"id1": "新しい名前"},
        "change_script": {"id1": {"script": "new.py", "args": ["--arg"]}},
        "change_button": {"id1": "id2"}
      },
      "on_other_click": {
        "other_id": {
          "enable": true,
          "change_script": {"script": "new.py", "args": ["--arg"]},
          "change_name": "新しい名前",
          "change_button": "target_id",
          "show": true
        }
      }
    }
  ]
}
```

### 設定項目の説明

#### window

| 項目 | 型 | 説明 | デフォルト |
|------|----|----|----------|
| title | string | ウィンドウタイトル | "ボタンランチャー" |
| responsive | boolean | レスポンシブ対応の有無 | true |
| width | number | ウィンドウ幅 | 800 |
| height | number | ウィンドウ高さ | 600 |

#### buttons

| 項目 | 型 | 説明 | デフォルト |
|------|----|----|----------|
| id | string | ボタンID（一意） | 必須 |
| name | string | ボタン表示名 | 必須 |
| row | number | グリッド行位置 | 0 |
| column | number | グリッド列位置 | 0 |
| script | string | 実行スクリプトパス | "" |
| args | array | スクリプト引数 | [] |
| enabled | boolean | 初期有効状態 | true |
| hidden | boolean | 初期非表示状態 | false |
| execution_mode | string | 実行モード（"background"または"sync"） | "background" |
| on_click | object | クリック時のイベント | {} |
| on_other_click | object | 他ボタンクリック時のイベント | {} |

#### on_click / on_other_click のイベント

| イベント | 説明 |
|---------|------|
| disable_buttons | 指定したボタンを無効化 |
| enable_buttons | 指定したボタンを有効化 |
| hide_buttons | 指定したボタンを非表示 |
| show_buttons | 指定したボタンを表示 |
| change_name | 指定したボタンの名前を変更 |
| change_script | 指定したボタンのスクリプトを変更 |
| change_button | 指定したボタンを別のボタンに切り替え |
| on_complete | スクリプト実行完了後に実行するイベント |

**注意**: `on_complete` 内のイベントは、スクリプト実行完了後に実行されます。バックグラウンド実行モードの場合、スクリプトが完了するまで待機してから実行されます。

### 使用例

#### 開始/停止ボタンの切り替え

```json
{
  "buttons": [
    {
      "id": "start_btn",
      "name": "開始",
      "row": 0,
      "column": 0,
      "script": "scripts/start.py",
      "enabled": true,
      "hidden": false,
      "execution_mode": "background",
      "on_click": {
        "disable_buttons": ["start_btn", "other_btn"],
        "hide_buttons": ["start_btn"],
        "show_buttons": ["stop_btn"],
        "change_button": {"start_btn": "stop_btn"},
        "on_complete": {
          "enable_buttons": ["stop_btn"]
        }
      }
    },
    {
      "id": "stop_btn",
      "name": "停止",
      "row": 0,
      "column": 0,
      "script": "scripts/stop.py",
      "enabled": true,
      "hidden": true,
      "execution_mode": "background",
      "on_click": {
        "disable_buttons": ["stop_btn"],
        "hide_buttons": ["stop_btn"],
        "show_buttons": ["start_btn"],
        "change_button": {"stop_btn": "start_btn"},
        "on_complete": {
          "enable_buttons": ["start_btn", "other_btn"]
        }
      }
    }
  ]
}
```

この例では：
- 「開始」ボタンをクリックすると、即座に他のボタンを無効化し、「停止」ボタンを表示します
- スクリプト実行完了後に「停止」ボタンを有効化します
- 「停止」ボタンをクリックすると、スクリプト実行完了後に「開始」ボタンと他のボタンを有効化します

#### 引数付きスクリプト実行

```json
{
  "buttons": [
    {
      "id": "run_btn",
      "name": "実行",
      "row": 0,
      "column": 0,
      "script": "scripts/run.py",
      "args": ["--mode", "auto", "--timeout", "30"],
      "execution_mode": "background"
    }
  ]
}
```

## RaspberryPiでの実行

RaspberryPiでも動作します。以下のコマンドでインストールしてください：

```bash
sudo apt-get update
sudo apt-get install python3-tk
python3 main.py
```

## ライセンス

MIT License