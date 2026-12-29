from app.rules import valid_people, clean_name
from app.main import render

def test_people():
    assert valid_people(1) and valid_people(10)
    assert not valid_people(0) and not valid_people(11)

def test_clean_name():
    assert clean_name("  Ana   B ") == "Ana B"

def test_page_escapes_names():
    html = render("home.html", signups=[("<script>x</script>", 2)])
    assert "<script>x</script>" not in html
    assert "&lt;script&gt;" in html
