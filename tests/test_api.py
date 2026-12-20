import os
os.environ["DB_PATH"] = "/tmp/rehnuma_test.db"
from fastapi.testclient import TestClient
from app.main import app

c = TestClient(app)

def test_health():
    j = c.get("/api/health").json()
    assert j["status"] == "ok" and j["services"] >= 8

def test_chat_found_and_language():
    j = c.post("/api/chat", json={"message": "مجھے پاسپورٹ بنوانا ہے"}).json()
    assert j["found"] and j["lang"] == "ur" and j["answer"]["service_id"] == "passport"

def test_chat_not_found_has_suggestions():
    j = c.post("/api/chat", json={"message": "pizza order karna hai"}).json()
    assert j["found"] is False and j["suggestions"]

def test_validation():
    assert c.post("/api/chat", json={"message": ""}).status_code == 422
    assert c.post("/api/chat", json={"message": "x" * 501}).status_code == 422

def test_service_detail_and_404():
    assert c.get("/api/services/bform?lang=ur").json()["service_id"] == "bform"
    assert c.get("/api/services/nope").status_code == 404

def test_feedback_and_stats():
    assert c.post("/api/feedback", json={"service_id": "bform", "helpful": True}).status_code == 204
    assert c.get("/api/stats").json()["total"] >= 1
    assert c.post("/api/feedback", json={"service_id": "nope", "helpful": True}).status_code == 404

def test_security_headers_and_static():
    r = c.get("/")
    assert r.status_code == 200 and r.headers["x-content-type-options"] == "nosniff"
    assert c.get("/manifest.webmanifest").status_code == 200
