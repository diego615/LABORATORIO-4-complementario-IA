from fastapi import FastAPI, UploadFile, HTTPException
import shutil
import os
from lab4_api_cv.services.image_service import analizar_imagen

app = FastAPI(title="API de Visión por Computadora")

@app.post("/analyze-image")
def analyze_image(file: UploadFile):
    path = f"data/{file.filename}"

    try:
        with open(path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        resultado = analizar_imagen(path)

        return {
            "mensaje": "Procesamiento exitoso",
            "resultado": resultado
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(path):
            os.remove(path)