#!/usr/bin/env python3
"""
サンプルスクリプト2
"""

import argparse
import sys


def main():
    parser = argparse.ArgumentParser(description="サンプルスクリプト2")
    parser.add_argument("--verbose", action="store_true", help="詳細出力")
    args = parser.parse_args()

    print("サンプルスクリプト2を実行中...")
    if args.verbose:
        print("詳細モードが有効です")
        print("ステップ1: 初期化")
        print("ステップ2: 処理実行")
        print("ステップ3: 終了処理")
    else:
        print("通常モードで実行中...")
    
    print("サンプルスクリプト2が完了しました")
    return 0


if __name__ == "__main__":
    sys.exit(main())