import threading
import uvicorn
from parser import listen_log
from api import app

if __name__ == "__main__":
    t = threading.Thread(target=listen_log, daemon=True)
    t.start()

    uvicorn.run(app, host="0.0.0.0", port=8000)
