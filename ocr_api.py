from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import ddddocr
import base64
from io import BytesIO
from PIL import Image
import uvicorn

app = FastAPI()
ocr = ddddocr.DdddOcr()

class OCRRequest(BaseModel):
    image_base64: str

@app.post("/ocr")
async def recognize_captcha(request: OCRRequest):
    try:
        image_data = base64.b64decode(request.image_base64)
        image = Image.open(BytesIO(image_data))
        image = image.convert('RGB')
        buffered = BytesIO()
        image.save(buffered, format="JPEG")
        img_bytes = buffered.getvalue()
        result = ocr.classification(img_bytes)
        return {"status": "success", "result": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)