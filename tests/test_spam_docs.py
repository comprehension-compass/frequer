"""The spam-document test (Hygiene.spam_doc_pattern): a gambling page goes, news that names gambling stays."""

from frequer.config import Hygiene, load_manifest
from frequer.hygiene import LineFilter, is_spam_doc


def test_a_page_goes_only_when_its_own_words_are_mostly_gambling() -> None:
    cfg = load_manifest("id").hygiene
    page = ["Daftar situs judi slot online terpercaya", "Agen Poker dan togel dengan jackpot besar"]
    news = ["Polisi menangkap dua orang yang bermain judi di Slawi.", "Warga senang karena desa kini aman."]
    long_news = ["Kasino itu tutup, kata polisi, dan judi serta taruhan dilarang.", *["Kota itu ramai sekali hari ini."] * 200]
    assert is_spam_doc(cfg, page)
    assert not is_spam_doc(cfg, news)
    assert not is_spam_doc(cfg, long_news)
    assert not is_spam_doc(Hygiene(), page)  # off by default: every other language is counted as before


def test_page_furniture_is_cut_and_a_line_that_is_all_furniture_goes() -> None:
    m = load_manifest("fi")
    web, sentences = m.hygiene, next(s for s in m.sources if s.name == "paracrawl-en-fi").hygiene
    assert sentences is not None
    article = LineFilter(web, "fi", lambda _line: ("fi", 1.0))
    assert article.accept("Viitteet[muokkaa | muokkaa wikitekstiä] Joukkue osallistui kisoihin.") == (
        "Viitteet Joukkue osallistui kisoihin.")
    single = LineFilter(sentences, "fi", lambda _line: ("fi", 1.0))
    assert single.accept("Etsitkö hotellia kohteessa Heavener? Hotels.com auttaa.") is None
    assert single.accept("Huuhtele astia puhtaalla vedellä ja kuivaa se.") is not None
