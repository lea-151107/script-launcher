#!/usr/bin/env python3
"""
サンプルスクリプト5 - グレーアウトテスト用
"""

import time


def main():
    print("サンプルスクリプト5を実行中...")
    print("このスクリプトは他のボタンをグレーアウトします")
    for i in range(3):
        print(f"処理中... {i+1}/3")
        time.sleep(1)
    print("サンプルスクリプト5が完了しました")
    return 0


if __name__ == "__main__":
    exit(main())