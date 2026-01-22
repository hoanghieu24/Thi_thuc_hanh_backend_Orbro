import time
from datetime import datetime

LOG_FILE = "tag.log"

registered_tags = {}

def process_line(line: str):
    parts = line.strip().split(",")
    if len(parts) != 4:
        return

    _, tag_id, cnt_str, _ = parts
    cnt = int(cnt_str)
    now = datetime.now()

    if tag_id not in registered_tags:
        return  

    tag = registered_tags[tag_id]

    if tag["last_cnt"] is None:
        print(f"[INIT] {tag_id} CNT={cnt} @ {now}")
    elif tag["last_cnt"] != cnt:
        print(f"[CNT CHANGE] Tag={tag_id} {tag['last_cnt']} → {cnt} @ {now}")

    tag["last_cnt"] = cnt
    tag["last_seen"] = now


def listen_log():
    with open(LOG_FILE, "r") as f:
        f.seek(0, 2)

        while True:
            line = f.readline()
            if not line:
                time.sleep(0.5)
                continue
            process_line(line)
