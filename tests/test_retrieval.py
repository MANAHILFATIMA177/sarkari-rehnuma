from app import retrieval as r

def test_roman_urdu_domicile():
    assert r.match("mujhe domicile banwana hai")[0] == "domicile"

def test_urdu_cnic():
    assert r.match("شناختی کارڈ کیسے بنوائیں")[0] == "cnic_first_time"

def test_bform():
    assert r.match("bache ka b form kaise banta hai")[0] == "bform"

def test_unknown_is_not_guessed():
    assert r.match("passport kaise banega")[0] is None
    assert r.match("what is the weather")[0] is None

def test_render_languages():
    assert r.render("domicile", "ur")["title"] == "ڈومیسائل سرٹیفکیٹ"
