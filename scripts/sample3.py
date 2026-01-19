#!/usr/bin/env python3
"""
サンプルスクリプト3
"""

import argparse
import sys


def main():
    parser = argparse.ArgumentParser(description="サンプルスクリプト3")
    parser.add_argument("--output", default="result.txt", help="出力ファイル名")
    args = parser.parse_args()

    print(f"サンプルスクリプト3を実行中...")
    print(f"出力ファイル: {args.output}")
    
    # サンプル処理
    with open(args.output, "w", encoding="utf-8") as f:
        f.write("サンプルスクリプト3の出力結果\n")
        f.write("処理が正常に完了しました\n")
    
    print(f"結果を {args.output} に保存しました")
    print("サンプルスクリプト3が完了しました")
    return 0


if __name__ == "__main__":
    sys.exit(main())