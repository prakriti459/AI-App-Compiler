from fastapi import FastAPI
from pydantic import BaseModel

from intent_extractor import extract_intent
from system_designer import design_system
from schema_generator import generate_schema
from validator import validate
from repair_engine import repair

from metrics import get_metrics

app = FastAPI()

class PromptRequest(BaseModel):
    prompt: str

@app.get("/")
def home():
    return {"message": "AI Compiler Running"}

@app.post("/generate")
def generate(req: PromptRequest):

    intent = extract_intent(req.prompt)

    design = design_system(intent)

    schema = generate_schema(design)

    validation = validate(schema)

    repaired_schema = repair(schema, validation)

    return {
        "intent": intent,
        "design": design,
        "schema": repaired_schema,
        "validation": validation,
        "metrics": get_metrics()
        


    }