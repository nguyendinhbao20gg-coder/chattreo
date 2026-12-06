import os
import random
import sys
import time
import requests

TOKEN = os.environ.get(
    "DISCORD_TOKEN",
    "MTQyOTEwNjkxMjY5NTI5MTkzNQ.GBAoF7.ofHAT7Hr9gRmcgItcOnm_4X_vt5Ep-j6TKZr1A",
).strip()

CHANNEL_ID = os.environ.get("DISCORD_CHANNEL_ID", "1579042045421559878").strip()

UNIT = "> #🌌_Ng Dbao • Tin Tin 星河倒卷天穹裂，陨星坠落震九霄。_☄️"

CONTENT = (
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                      "
    f"{UNIT}                                      "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                      "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                      "
    f"{UNIT}                                      "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                      "
    f"{UNIT}                                 "
    f"{UNIT}                             "
    f"{UNIT}                                      "
    f"{UNIT}                                      "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    f"{UNIT}                                 "
    "🌌_Ng Dbao • Tin Tin Ng Dbao • Tin Tin ☄️🌌 群星臣服无尽苍穹。_☄️"
)

MIN_DELAY = 45
MAX_DELAY = 90


def send_message(session: requests.Session) -> bool:
    url = f"https://discord.com/api/v9/channels/{CHANNEL_ID}/messages"
    headers = {
        "Authorization": TOKEN,
        "Content-Type": "application/json",
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/131.0.0.0 Safari/537.36"
        ),
    }
    payload = {"content": CONTENT}

    try:
        resp = session.post(url, headers=headers, json=payload, timeout=20)
    except requests.RequestException as exc:
        print(f"[WARN] Lỗi mạng: {exc}. Thử lại sau 15s...")
        time.sleep(15)
        return True

    if resp.status_code in (200, 201):
        print(f"[OK] Đã gửi nội dung tới channel {CHANNEL_ID}")
        return True

    if resp.status_code == 429:
        retry_after = 30.0
        try:
            data = resp.json()
            retry_after = float(data.get("retry_after", 30.0)) + 5.0
        except Exception:
            pass
        print(f"[RATE-LIMIT 429] Bị giới hạn tốc độ, nghỉ {retry_after:.1f}s...")
        time.sleep(retry_after)
        return True

    if resp.status_code == 401:
        print("[FATAL 401] Token không hợp lệ hoặc đã chết. Dừng tool để bảo vệ tài khoản.")
        return False

    if resp.status_code == 403:
        print(f"[ERROR 403] Không có quyền gửi tin nhắn vào channel {CHANNEL_ID}.")
        time.sleep(60)
        return True

    print(f"[ERROR {resp.status_code}] {resp.text[:200]}")
    time.sleep(20)
    return True


def main() -> None:
    if not TOKEN or not CHANNEL_ID:
        print("[ERROR] Thiếu TOKEN hoặc CHANNEL_ID.")
        sys.exit(1)

    print("=== TINTIN DISCORD TREO TOOL STARTED ===")
    print(f"Channel ID: {CHANNEL_ID} | Delay: {MIN_DELAY}-{MAX_DELAY}s")

    with requests.Session() as session:
        while True:
            keep_going = send_message(session)
            if not keep_going:
                break
            wait_time = random.uniform(MIN_DELAY, MAX_DELAY)
            print(f"[WAIT] Nghỉ {wait_time:.1f}s trước lần gửi tiếp theo...")
            time.sleep(wait_time)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[STOP] Đã dừng tool.")
