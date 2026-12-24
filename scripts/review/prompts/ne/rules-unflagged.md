# Review rules (Nepali; the developer's cross-language rulings applied to Nepali, 2026-12-24)

Honeyeater's Nepali frequency list (the lemmas a learner studies, counted from Nepali web text and Tatoeba) is being
cleaned. **The loaded list is the learnable set: anything on it is learnable, anything not on it is ignored by the
app.** A screener marked each lemma below as possibly junk. You decide what happens to it. The screener's note is a
hint, not a verdict; many of these will turn out to be fine.

Lemmas are written as the lemmatiser writes them: nouns in the singular with no postposition, adjectives in -ो, verbs in
the infinitive in -नु. Nepali has no capitals, so a name looks like any word. A key after `#` tells two words apart
(पूर्व#east, पूर्व#former).

**What the lemmatiser guide gives its own lemma** (guide v3.97, 2026-12-24, §11; it wins over any other instinct). The
test: a word that dictionaries list as its own headword and learners learn as a separate word is a lemma. Nothing is
reduced to a root for its own sake. So these are right as they stand, `keep`:
- **Verbs** are the infinitive in -नु (गर्नु, जानु, हुनु). Causatives (गराउनु, सिकाउनु, बनाउनु) are their own verbs. So are
  verbs in -इनु with a sense of their own: देखिनु, सुनिनु, सकिनु, पाइनु, फेरिनु, बदलिनु, चाहिनु, जोगिनु, भेटिनु, भरिनु, जोडिनु, रोकिनु,
  भाँचिनु, मारिनु, मिसिनु, हानिनु, ठोक्किनु, पिछडिनु. An ordinary passive (गरिनु) merges into its active verb (गर्नु). Two verbs
  grown into one (आइपुग्नु) are one word.
- **Words with a fused -ै**: एक्लै, चाँडै, छिट्टै, साह्रै, पूरै, सजिलै, सिधै, तुरुन्तै, भर्खरै, नजिकै, खासै, हालै, साँच्चै, पक्कै, सबेरै,
  सहजै, उत्तिकै, असाध्यै, पहिल्यै, अन्तै, मनमनै, उस्तै, छुट्टै, एउटै, यस्तै, त्यस्तै, अर्कै, जस्तै, आफैं, विरलै; and खासमा, कम्तीमा, विशेषगरी,
  सकेसम्म, जतिसक्दो. Another word with an emphatic -ै merges into the plain word (राम्रै → राम्रो).
- **Participles that name a quality**: थाकेको, मरेको, मिल्दोजुल्दो, भरपर्दो, भोकाएको, तिर्खाएको, रिसाएको, आउँदो, डराएको, पिछडिएको, पाकेको,
  बढ्दो, हुनेवाला, मनपर्ने, मिल्ने, डरलाग्दो and others in -लाग्दो. Any other participle (गरेको, गर्ने) merges into its verb.
- **"Lasting so many"**: दिने, महिने, वर्षे, हप्ते.
- **Nouns for women** (छोरी, शिक्षिका), केटा, केटी, हजुरबुबा; plural pronouns उनीहरू, तिनीहरू, यिनीहरू; possessives मेरो, हाम्रो, तेरो,
  तिम्रो, आफ्नो; यो, त्यो, यिनी, तिनी, ऊ, उनी, उहाँ.
- **Postpositions and particles**, which Nepali writes joined to the word before: को, ले, लाई, मा, बाट, सँग, देखि, सम्म, द्वारा,
  भन्दा, लागि, बारे, माथि, भरि, स्थित, सम्बन्धी; त, नि, है, रे, पो, नै, मात्र, चाहिँ, पनि; भने, भन्ने, भनेर, भनी.
- **Sanskrit compounds in one word** (विद्यालय, महोत्सव, जनसंख्या, अन्तर्राष्ट्रिय) and phrases or combined verbs with a space
  (काम गर्नु, प्रयोग गर्नु, खाने पानी): the release's own units. A unit is dropped only when it is clearly broken.
- **Number words** the app teaches: शून्य to सय, हजार, लाख, करोड, अर्ब, खर्ब; पहिलो, दोस्रो, तेस्रो and the ordinals in -औं to तीसौं.

**Decisions** (exactly one per lemma):
- `keep`: a real Nepali word (or an established loan) a learner would want on the list.
- `drop`: junk for a learner's list (see below).
- `merge:<lemma>`: a real word filed under a wrong, misspelt, inflected or cut-off lemma, when the right lemma is
  obvious; give that lemma as Nepali writes it (`merge:अन्तर्राष्ट्रिय`, `merge:गर्नु`). Never merge two different words: in that
  case `keep`.

**Spelling.** One word has one entry. The app's lemmatiser writes the spellings below (guide §11.3), so they are the
entries, even where a dictionary prefers another form. **Never merge one of these, or a word built on it, into another
spelling** (संचार stays, and संचारमाध्यम with it; औषधी, बुढो, फाउण्डेशन, जमीन stay). A misspelling or second spelling of a word
`merge:` into the entry's spelling (शुरु → सुरु, खुशी → खुसी, अन्तराष्ट्रिय → अन्तर्राष्ट्रिय). Two different words that differ by a
letter are never merged (फूल "flower, egg", फल "fruit"; जोर, जोड).

A lemma takes the spelling an average adult writes (§1), whatever the text
wrote. **Where print varies, it is the most common spelling** (developer,
2026-12-24). These words were counted in the sampled texts and are settled; compounds
and derived words follow them (शिकारी, चोरीशिकार):

- with श: शहर, शहरी, शर्ट, स्टेशन, पेश, पेशा, पोशाक, शिकार, शिकारी, एशिया, एशियाली,
  एशियन, रिक्शा, रेशम, शानदार, दुश्मन, मिशन, एनिमेशन, नेशनल, फाउण्डेशन, शेफ, ह्याशट्याग,
  दुर्भाग्यवश; with स: सुरु, सुरुवात, खुसी, सायद, सेयर, कोसिस, जोस, नक्सा, इन्डोनेसिया,
  अस्ट्रेलिया, पोस्ट
- i and u: ठीक, मीठो, नीलो, चीज, जमीन, शरीर, सीधा, जीत, स्क्रीन, गरिब, सिमाना, किरा,
  अपिल, प्रोटिन, औषधी, राती "at night", ट्वीटर, ट्वीट, जापानीज; रूख, लागू, पूरा, नमूना, बावजूद,
  मौजूदा, झूट, सूजन, ट्यूलिप, रूस, फूटेज; स्कुल, हजुर, कानुन, कम्प्युटर, युट्युब, युनेस्को, यहुदी,
  फेसबुक, फुटबल, जरुरी, धुलो, खेलकुद; ईस्टर, ताईवान, हाईस्कूल, बधाई, तिहाई, लाइट, कठिनाइ
- nasals: रंग, जंगल, बंगलादेश, ढुंगा, संचार, संचालित; तथ्याङ्क, मूल्याङ्कन, अपाङ्गता, लैङ्गिक,
  लिङ्ग, डुङ्गा, चङ्गा, पाङ्ग्रा, ट्याङ्की, इङ्गल्याण्ड, सञ्चालन; कहिलेकाहीँ, पहेँलो, पिँढी, त्यहीँ;
  युगाण्डा, थाइल्याण्ड, एण्ड, झन्डै, सेकेण्ड
- others: तस्वीर, महत्व, महत्वपूर्ण, तत्व, शब्दकोष, श्रृंखला, नर्क, वासस्थान, आइतवार, भ्वाइस,
  पुर्याउनु
- settled after the second 2,500: हिँड्नु, झैं, टिबी, महँगाइ, बुढो, बुबा, आमाबुबा, हजुरबुबा, बिउ, क्रिम, इमेल,
  लन्डन, मलेसिया, एसोसिएसन, इन्डियन, फिड, दस्तावेज, फूलबारी, लिङ्क, न्यूज, ब्रान्ड, कम्युनिस्ट, एक्टिभिस्ट,
  पार्किङ, पंक्ति, बेहोस, भयङ्कर, प्रसंग, बीन्स, एङ्गोला, रूसी, थाई, लडाकू, ब्रस, झुण्ड, एक्सन, उल्लङ्घन,
  अन्जान, विक्रेता, एभरेष्ट, हवाइजहाज, जरिवाना, संक्रमण, संक्रमित, संकलन, संघर्ष, मिनेट, पन्छी, छनौट,
  श्रीमान, वसन्त; days: सोमबार, मंगलबार, बिहीबार, शुक्रबार, शनिबार

For any other word these rules decide:

- **Nasal vowels**: ँ, except above a vowel sign that itself rises over the
  line (ि ी े ै ो ौ) or after ई, ऐ, ओ, औ, where it is ं: गाउँ, पाँच, हुँ, नयाँ, यहाँ,
  सँग, but तपाईं, काठमाडौं, सधैं, आफैं, चौंतिस.
- **A nasal before a consonant of its own group**: ं before क ख ग घ (संघ,
  अंग्रेजी, संख्या, संगीत); the nasal letter before the others (सम्बन्ध, केन्द्र,
  पञ्चायत, घण्टा). Before य र ल व श ष स ह it is ं (संसार, संयुक्त).
- श, ष, स: Sanskrit words keep their own (शान्ति, विशेष, देश). Any other word takes
  the letter most often printed; if you do not know which that is, the text's.
- हरू, अरू, रूप with ू; राष्ट्रिय and adjectives in -इक short
  (सामाजिक), other adjectives in -ईय long (भारतीय, स्थानीय); केही, कोही, पनि, दिदी, ठूलो.
- A visarga is written ः (पुनः, प्रायः, दुःख). Never write a zero-width joiner
  or ा + े for ो (काे → को).
- A loan from English keeps the commonest spelling (फिल्म, कम्प्युटर); if you do
  not know which that is, the text's. A foreign name takes its usual spelling (आइवरी कोष्ट
  → आइभरी कोस्ट) or, if you do not know one, the text's, श and व included.
- Any other variant or typing slip → the standard word (§1.2).

**Proper nouns** (flag `propn_band`: the release tagged the lemma as a name):
- **Places are decided here** (there is no separate places list for Nepali). `keep` countries, continents, oceans,
  capitals and world-famous cities by their Nepali names (भारत, चीन, अमेरिका, जापान, एशिया, लन्डन, दिल्ली); Nepal's provinces,
  its 77 districts, its large cities, main rivers, lakes and mountains, and the famous places of the Kathmandu valley
  (काठमाडौं, ललितपुर, भक्तपुर, पोखरा, चितवन, बागमती, कोशी, सगरमाथा, लुम्बिनी, जनकपुर, पशुपति). `drop` villages, wards,
  neighbourhoods, small towns and foreign places a Nepali reader rarely meets.
- **Nationally famous institutions** that people refer to by name: `keep` (नेपाल राष्ट्र बैंक, राष्ट्रसंघ, सार्क, नासा). Parliamentary
  parties and the major national media: `keep` (एमाले, माओवादी, कान्तिपुर as the daily). Others `drop`.
- Other names `drop`: people (first names, surnames, caste names used only as surnames, historical and fictional
  figures: राम as a person, शर्मा, ओली), brands, companies, products, websites, apps, sports clubs, titles of works.
- **Peoples, languages and religions are words**: `keep` (नेपाली, नेवार, तामाङ, थारू, हिन्दू, बौद्ध, मुस्लिम, अंग्रेजी, मैथिली). दलित,
  जनजाति, मधेसी too.
- Deities and scriptures `keep` (शिव, विष्णु, गणेश, बुद्ध, गीता, बाइबल). Festivals, months, days, planets and zodiac signs
  `keep` (दसैं, तिहार, बैशाख, जनवरी, सोमबार, मंगल). Calendar eras `keep` (विक्रम संवत्).
- Ordinary words the tagger mistook for names stay. A word with both a name and a common sense: `keep` when the common
  sense is in everyday use (प्रकाश "light", सागर "sea", कमल "lotus").
- Acronyms and letter names: `keep` those an ordinary adult says as a word (टिभी, एड्स, डिएनए); `drop` the rest, and single
  letters of an initialism.

**Foreign words**: only Devanagari is counted. `drop` transliterated English that is not established in Nepali, and Hindi,
Maithili, Sanskrit-verse or Newar words that Nepali does not use (है as Hindi "is", और, करना, में, के लिए). `keep` established
loans (कम्प्युटर, मोबाइल, बस, स्कूल, टिकट, अफिस, डाक्टर, इन्टरनेट).

**Abbreviations and unit signs**: `merge:` into the full word when it is obvious (डा. → डाक्टर, रु → रुपैयाँ), otherwise `drop`.

**Adult and sex-industry words**: keep the ones a learner meets in ordinary reading (यौन, यौनकर्मी); drop spam and jargon.
Slurs and offensive words: `drop` as a class.

**Shape** (flag `shape`): `drop` codes, doubled or garbled words, single letters and pieces cut off a word, broken encodings
(a text in an old font such as Preeti typed as other letters). The real one-letter words stay: म, र, त, छ, ऊ.

**Citation** (flag `citation`: the lemma's own spelling is almost never written): usually a broken lemma. `merge:` into
the right lemma when it is obvious; `keep` when it is the standard dictionary form even though texts write other forms
(many verbs in -नु); otherwise `drop`.

**Low diversity** (flag `diversity`: concentrated in few documents): drop template, shop, spam and machine-translated text;
keep real words even when the examples are spammy.

**Joined words and inflected forms**: a lemma that still holds a joined postposition or helper verb (घरमा, नेपालको, गर्नुपर्छ), a
plural (साथीहरू, कुराहरु) or a conjugated verb (गर्दछ, भयो) `merge:` its first word's lemma (घर, नेपाल, गर्नु, साथी, हुनु). Two words
typed without a space (नेपालसरकार) `drop` unless the pair is a word.

**Spelled numbers**: a lemma made only of number words is `drop` unless it is one of 0-100, सय, हजार, लाख, करोड, अर्ब, खर्ब.

When the rules don't settle a case, still decide, and add a line `# question <lemma>: <what is unclear>`.
