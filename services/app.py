from fastapi import FastAPI

app = FastAPI()


@app.post("/object-detect")
async def object_detect():
    return {"bboxes": []}


@app.post("/denoise")
async def denoise():
    return {"image": "denoised"}


@app.post("/extract")
async def extract():
    return {"mask": "mask"}


@app.post("/change-bg")
async def change_bg():
    return {"image": "changed"}


@app.post("/beautify")
async def beautify():
    return {"image": "beautified"}


@app.post("/llm")
async def llm():
    return {"text": "response"}


@app.post("/vlm")
async def vlm():
    return {"text": "response"}
