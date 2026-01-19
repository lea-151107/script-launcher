#!/usr/bin/env python3
"""
サンプルスクリプト4 - グレーアウトテスト用
"""

import time


def main():
    print("サンプルスクリプト4を実行中...")
    print("このスクリプトは他のボタンをグレーアウトします")
    for i in range(3):
        print(f"処理中... {i+1}/3")
        time.sleep(1)
    print("サンプルスクリプト4が完了しました")
    return 0


if __name__ == "__main__":
    exit(main())