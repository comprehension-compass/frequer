# Review rules (Indonesian; adapted from the developer's binding es/de/ru rules, 2026-12-24)

Honeyeater's Indonesian frequency list (the lemmas a learner studies, counted from Indonesian web text and Tatoeba) is
being cleaned. **The loaded list is the learnable set: anything on it is learnable, anything not on it is ignored
by the app.** Each lemma below was flagged by an automatic heuristic. You decide what happens to it. The flag says
why it was sent; it is evidence, not a verdict.

Lemmas are written as the lemmatiser writes them: verbs in the active form (membeli for *dibeli, kubeli, beli!*), nouns and
adjectives without plural doubling (buku for *buku-buku*) and without superlative ter- (besar for *terbesar*), and every word
without the endings -nya, -ku, -mu, -lah, -kah, -tah, -pun (buku for *bukunya*, siapa for *siapakah*). Spelling is today's standard
(provinsi, risiko, napas). Proper nouns keep their capital; common words are lower case. A key after `#` tells two words
apart (halaman#page). Multi-word entries (`rumah sakit`, `oleh karena itu`, `tergantung pada sesuatu`) are the
release's units: `keep` unless clearly broken.

**What the lemmatiser guide gives its own lemma** (guide §12, v3.96, 2026-12-24; it wins over any older example or
decision). The test: a word that dictionaries list as its own headword and learners learn as a separate word is a
lemma. Nothing is reduced to a root for its own sake. So these are right as they stand, `keep`:
- **Derived words**: ber-, ter-, memper- verbs (berjalan, tertidur, memperbaiki), -kan and -i verbs beside the plain one
  (membeli, membelikan; menduduki), ke-…-an verbs (kehujanan), and every noun made with peN-, -an, ke-…-an, per-…-an
  (penulis, makanan, kebersihan, pekerjaan). Never merge one into its root or into another derived word.
- **Verbs in their active form**, meN- where the verb has one (membeli, menulis), and the verbs without a prefix (makan,
  minum, tidur, datang, pergi, tahu, ikut). Everyday short verbs that dictionaries list keep their form beside the long
  one: jadi, minta, coba, mohon, harap, kira, pikir, main, tanya, jalan, kerja, dapat, buka, tutup; so do the quoting
  words kata, ujar, ucap, tutur, ungkap, papar, jelas, tegas, tambah.
- **Doubled words with their own meaning**: laki-laki, kupu-kupu, tiba-tiba, hati-hati, kira-kira, rata-rata, masing-masing,
  undang-undang, oleh-oleh, sayur-mayur, jalan-jalan, pura-pura, sehari-hari, buah-buahan.
- **se- words**: seorang, sebuah, sehari, setahun, sedunia, sebanyak, sejauh, selama; ordinals (pertama, kedua, ketiga).
- **Words that carry an ending as part of the word**: hanya, punya, apakah, adalah, ialah, bukankah, meskipun, walaupun,
  bagaimanapun, hendaklah, and the adverbs in -nya (akhirnya, biasanya, misalnya, sebenarnya, sebelumnya, sebaiknya,
  tampaknya, umumnya, pokoknya, satu-satunya, setidaknya, sepertinya).
- **Words of the spoken language that are words of their own**: nggak, lho, tak, kok, sih, dong, deh, kayak, banget, cuma,
  bikin, ngobrol, cewek, cowok, gue, lu; and the short forms of address pak, bu, mas, mbak, kak, dik.
- **Every personal pronoun**: saya, aku, kamu, engkau, kau, Anda, kalian, dia, ia, beliau, kami, kita, mereka.
- **Words always written with a capital**: Anda, Tuhan, Allah, days and months (Senin, Agustus), religions (Islam, Kristen,
  Hindu), Muslim, Yahudi.

**Decisions** (exactly one per lemma):
- `keep`: a real Indonesian word (or an established loan) a learner would want on the list.
- `drop`: junk for a learner's list (see below).
- `merge:<lemma>`: a real word filed under a wrong, misspelt, inflected or cut-off lemma, when the right lemma is
  obvious; give that lemma as Indonesian writes it, lower case unless it is a proper noun (`merge:membeli` for *dibeli*,
  `merge:provinsi` for *propinsi*, `merge:buku` for *bukunya*). Never merge two different words: in that case `keep`.
- `pending-names`: a place name (country, region, province, city, town, river, mountain, island...). Do not judge whether
  it is learnable: a separate reviewed list decides that.

**Proper nouns** (flag `propn_band`: the release tagged the lemma PROPN):
- Place names: `pending-names`.
- **Nationally famous institutions** that people refer to by name are learnable: `keep` (DPR, MPR, KPK, Polri, TNI, KPU, BPS,
  Bank Indonesia, Mahkamah Agung, Mahkamah Konstitusi, Pertamina, PLN, Garuda Indonesia, BPJS, MUI, UI, UGM, ITB, PBB, ASEAN, WHO,
  Unesco, Uni Eropa, NATO). Regional branches and specialist agencies `drop`.
- Other names drop: people (first names, surnames, historical and fictional figures: Tom, Budi, Soekarno), brands, companies,
  products, websites, apps, minor organisations, sports clubs, titles of works.
- Household-name companies and state companies people refer to by name `keep` (Pertamina, Garuda, PLN, Telkom); other companies,
  brands and web services `drop` (Facebook, Google, Samsung, Tokopedia, Toyota).
- Parliamentary parties and the major national media `keep` (PDIP, Golkar, Gerindra, PKB, PKS, Demokrat, NasDem, PAN; Kompas, Tempo,
  TVRI, RRI, Antara); minor ones `drop`.
- Peoples and languages `keep` (Jawa, Sunda, Batak, Melayu, Arab, Inggris, Jepang): a lemma that is both a people and a place is `keep`.
- Holidays, planets, deities and scriptures `keep` (Lebaran, Idulfitri, Natal, Ramadan, Mars, Allah, Yesus, Buddha, Alquran, Alkitab).
- Common words the tagger mistook for names (a capitalised common noun in a title or heading): `merge:` the lower-case
  lemma. If the capitalised lemma is only the common word capitalised, always merge it (Presiden → presiden, Kota → kota).
- Acronyms an ordinary adult meets in everyday life `keep` (KTP, SIM, NPWP, WIB, WNI, RT, RW, SD, SMP, SMA, TK, AS, TV, HP, DNA, CD,
  PDF, USB, HIV); company, brand and specialist acronyms `drop`.
- A word with both a name and a common sense (Bunga/bunga, Indah/indah): judge the lemma as written. A capitalised one that is a
  first name drops; one that is a place is `pending-names`.

**Foreign words** (flag `foreign`): `drop` English, Arabic, Javanese or other words that are not established in Indonesian
(the, and, business, home, new); `keep` established loans, in the way Indonesian writes them (online, email, film, internet, blog, game,
gadget, smartphone, link, download as Indonesian writers use it), and Arabic religious words Indonesians use (salat, zakat,
insyaallah, halal). A real Indonesian word that looks English stays (air, dan, main, pun, sore, film, bank). Clearly Malaysian
Malay words are judged by the examples.

**Chat, spoken and old spellings** of an ordinary word `merge:` the standard word when it is obvious (yg → yang, udah → sudah,
aja → saja, kalo → kalau, gimana → bagaimana, tdk → tidak, dgn → dengan, liat → melihat, resiko → risiko, propinsi → provinsi,
ijin → izin, sekedar → sekadar, praktek → praktik, analisa → analisis, atlit → atlet). The spoken words listed above stay.

**Abbreviations**: `merge:` into the full word when it is obvious (tgl → tanggal, jl → jalan, bpk → bapak), otherwise `drop`.
Unit symbols (kg, km, cm, ml, rp) `drop`.

**Adult and sex-industry words**: keep the ones a learner meets in ordinary reading (seks, porno); drop spam and jargon that only
web spam makes frequent, and online gambling spam (togel, slot gacor, bandarq). Slurs `drop` as a class.

**Shape** (flag `shape`): a hyphenated word is judged like any other word. `keep` real hyphenated and doubled words
(laki-laki, undang-undang, se-Indonesia); `merge:` a plain plural or intensive doubling into the single word (buku-buku → buku,
besar-besar → besar); `drop` codes and splitter junk. A prefix or ending standing alone (ber, meng, nya, lah) and a piece
cut mid-word `drop`, or `merge:` into the word when it is obvious. Single letters `drop`.

**Citation** (flag `citation`: the lemma's own spelling is almost never written as a word): usually a broken lemma, but
a verb met mostly in the passive is right in its active form (*diduga* → menduga: `keep`). `merge:` when the right lemma is
obvious (*mempengaruhi* → memengaruhi); otherwise `drop`.

**Low diversity** (flag `diversity`: concentrated in few documents): `drop` template, shop, spam or gambling text; `keep` real
words even when the examples are spammy.

**Spelled numbers**: a lemma made only of number words is `drop` unless it is one of 0-30, the tens, seratus, ratus, seribu, ribu, juta, miliar,
triliun; ordinals 1-30 and number-derived ordinary words (pertama, setengah, seperempat, puluhan, ratusan) decide normally.

**Inflected forms and broken lemmas** (fragments are merged, not dropped):
- A passive or person form filed as a lemma (*dibeli, kulihat, dilakukan*): `merge:` the active verb (membeli, melihat, melakukan).
- A form with an ending (*bukunya, rumahku, bacalah, apapun*): `merge:` its lemma (buku, rumah, membaca, apa).
- A verb with the wrong sound change or a stem that is not a word (*menyuci* → mencuci, *merubah* → mengubah):
  `merge:` the right verb.
- A preposition written onto its word (*disini, dirumah, keatas*): `merge:` the word without it (sini, rumah, atas).
- Two words run together (*terimakasih, kerjasama, tandatangan*): `merge:` the phrase as the release writes it (terima kasih, kerja sama,
  tanda tangan).
- Garbled letters or a cut-off piece: `merge:` the real word when it is obvious, otherwise `drop`.

A rare but real word `keep`: how rare it is decides only when a learner meets it.

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
