import pytest
from app import retrieval as r

@pytest.mark.parametrize("q,sid", [
    ("mujhe domicile banwana hai", "domicile"),
    ("شناختی کارڈ کیسے بنوائیں", "cnic_first_time"),
    ("bache ka b form kaise banta hai", "bform"),
    ("ڈومیسائل بنوانا ہے", "domicile"),
    ("birth certificate chahiye", "birth_certificate"),
    ("mera cnic expire ho gaya", "cnic_renewal"),
    ("cnic gum ho gaya", "cnic_renewal"),
    ("passport kaise banega", "passport"),
    ("pasport banwana hai", "passport"),            # typo
    ("domicle certificate", "domicile"),            # typo
    ("driving licence kaise banta hai", "driving_licence"),
    ("ڈرائیونگ لائسنس", "driving_licence"),
    ("nikah nama registration", "marriage_certificate"),
    ("meri shaadi hoi hai mujhe apne id card pe naam change karwana hai father ki jagah husband ka naam", "cnic_marriage_update"),
    ("shadi ke baad cnic mein husband ka naam", "cnic_marriage_update"),
    ("شادی کے بعد شناختی کارڈ پر شوہر کا نام", "cnic_marriage_update"),
    ("نکاح نامہ", "marriage_certificate"),
])
def test_matches(q, sid):
    assert r.match(q)[0] == sid

@pytest.mark.parametrize("q", ["what is the weather", "pizza order karna hai", "tax return file karna hai", "hello"])
def test_unknown_is_not_guessed(q):
    assert r.match(q)[0] is None

def test_render_all_languages():
    for sid in r.SERVICES:
        for lang in ("en", "ur"):
            a = r.render(sid, lang)
            assert a["documents"] and a["steps"] and a["sources"]
    assert r.render("domicile", "ur")["title"] == "ڈومیسائل سرٹیفکیٹ"

def test_detect_language():
    assert r.detect_language("مجھے") == "ur" and r.detect_language("hello") == "en"
