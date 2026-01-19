#!/usr/bin/env python3
"""
停止スクリプト - サンプル
"""

import argparse
import sys


def main():
    parser = argparse.ArgumentParser(description="停止スクリプト")
    parser.add_argument("--force", action="store_true", help="強制停止")
    args = parser.parse_args()

    print(f"停止スクリプトを実行中...")
    if args.force:
        print("強制停止モードで実行します")
    else:
        print("通常停止モードで実行します")

    print("停止スクリプトが完了しました")
    return 0


if __name__ == "__main__":
    sys.exit(main())