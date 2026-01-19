#!/usr/bin/env python3
"""
サンプルスクリプト1
"""

import time


def main():
    print("サンプルスクリプト1を実行中...")
    for i in range(5):
        print(f"カウント: {i+1}")
        time.sleep(0.5)
    print("サンプルスクリプト1が完了しました")
    return 0


if __name__ == "__main__":
    exit(main())