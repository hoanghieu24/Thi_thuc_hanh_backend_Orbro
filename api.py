from fastapi import FastAPI, HTTPException
from parser import registered_tags

app = FastAPI()

@app.post("/tags")
def register_tag(tag: dict):
    tag_id = tag["id"]
    desc = tag.get("description", "")

    if tag_id in registered_tags:
        raise HTTPException(400, "Tag already exists")

    registered_tags[tag_id] = {
        "description": desc,
        "last_cnt": None,
        "last_seen": None
    }

    return {"message": "Tag registered"}


@app.get("/tags")
def get_tags():
    return registered_tags


@app.get("/tag/{tag_id}")
def get_tag(tag_id: str):
    if tag_id not in registered_tags:
        raise HTTPException(404, "Tag not found")
    return registered_tags[tag_id]


@app.get("/health")
def health():
    return {"status": "ok"}
