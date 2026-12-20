import os
os.environ["DB_PATH"] = "/tmp/rehnuma_test.db"
from fastapi.testclient import TestClient
from app.main import app
from app import retrieval

c = TestClient(app)
Q = ("mn ne bahir jaaana hai toa mn ne passport bnwaana hai uske liya kiya kiya chahiye hoa ga "
     "ar parents ko saath l k jaana zarori hai")


def test_roman_urdu_gets_urdu_reply():
    j = c.post("/api/chat", json={"message": Q}).json()
    assert j["found"] and j["lang"] == "ur" and j["answer"]["service_id"] == "passport"
    assert any("\u0600" <= ch <= "\u06FF" for ch in j["answer"]["title"])


def test_english_stays_english():
    assert retrieval.detect_language("how do I get a passport") == "en"
    assert retrieval.detect_language("passport fee") == "en"


def test_specific_question_gets_direct_answer_first():
    j = c.post("/api/chat", json={"message": Q}).json()
    intents = [b["intent"] for b in j["focus"]]
    assert intents[0] == "parents" and "documents" in intents and "abroad" in intents


def test_plain_request_has_no_focus():
    j = c.post("/api/chat", json={"message": "passport banwana hai"}).json()
    assert j["focus"] == []


def test_fee_question_is_narrow():
    j = c.post("/api/chat", json={"message": "passport ki fee kitni hai"}).json()
    assert [b["intent"] for b in j["focus"]] == ["fee"]
