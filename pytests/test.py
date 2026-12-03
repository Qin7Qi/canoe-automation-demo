"""最小连通性验证：Dispatch CANoe.Application 并打印版本；失败返回 1，便于 CI 判定。"""

import sys

import win32com.client


def main():
    try:
        canoe = win32com.client.Dispatch("CANoe.Application")
        print(f"SUCCESS: CANoe.Application dispatched. Version: {canoe.Version}")
        canoe.Quit()  # 清理
        return 0
    except Exception as exc:
        print(f"FAILED to dispatch CANoe: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
