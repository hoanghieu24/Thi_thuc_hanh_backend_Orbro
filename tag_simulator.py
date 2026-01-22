import time
from datetime import datetime

TAG_IDS = [
    "fa451f0755d8",
    "ab1234567890",
    "cd9876543210"
]

cnt_map = {
    "fa451f0755d8": 0,
    "ab1234567890": 0,
    "cd9876543210": 0,
}

LOG_FILE = "tag.log"

def generate_tag_line(tag_id):
    cnt_map[tag_id] += 1

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S.%f")[:-3]
    return f"TAG,{tag_id},{cnt_map[tag_id]},{timestamp}"

if __name__ == "__main__":
    with open(LOG_FILE, "a") as f:
        while True:
            for tag_id in TAG_IDS:
                line = generate_tag_line(tag_id)

                print(line)         
                f.write(line + "\n") 
                f.flush()           

                time.sleep(1)
