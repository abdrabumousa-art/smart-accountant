from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from decimal import Decimal

app = FastAPI(title="المحاسب الذكي API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

class JournalLine(BaseModel):
    account_code: str
    description: str = ""
    debit: Decimal = Field(default=Decimal("0"), ge=0)
    credit: Decimal = Field(default=Decimal("0"), ge=0)

class JournalEntry(BaseModel):
    date: str
    description: str
    lines: list[JournalLine]

@app.get("/")
def health():
    return {"status": "ok", "app": "المحاسب الذكي", "version": "0.1.0"}

@app.get("/api/dashboard")
def dashboard():
    # بيانات تجريبية فقط، ستستبدل ببيانات قاعدة البيانات
    return {"currency": "ILS", "revenue": 48250, "expenses": 21780, "net_profit": 26470, "demo": True}

@app.post("/api/journal/validate")
def validate_entry(entry: JournalEntry):
    debit = sum((line.debit for line in entry.lines), Decimal("0"))
    credit = sum((line.credit for line in entry.lines), Decimal("0"))
    return {"balanced": debit == credit, "total_debit": str(debit), "total_credit": str(credit), "difference": str(debit-credit)}

@app.post("/api/assistant/command")
def assistant_command(payload: dict):
    # نقطة اتصال تجريبية؛ لا تنفذ أوامر محاسبية حتى ربط نموذج AI
    command = str(payload.get("command", "")).strip()
    return {"received": bool(command), "command": command, "status": "demo", "message": "تم استلام الأمر. يلزم ربط نموذج الذكاء الاصطناعي ومحرك العمليات قبل التنفيذ الفعلي."}
