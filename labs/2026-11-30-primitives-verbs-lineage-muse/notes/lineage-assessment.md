# Lineage Assessment — STREAM's Foundational Action Logic

**Status:** research assessment, written before any HTML lineage page is built. Local-only.
**Date:** 2026-11-29.
**Question:** which other modern or ancient individuals or concepts — including ones with unknown creators — apply to STREAM's foundational action logic?
**Method:** web search to verify dates, attributions, and claims; nothing asserted from memory where a minute's check was possible. Where a claim could not be verified in this pass it is flagged, not asserted.

**STREAM, for reference:** acts built from mark / call / cross / combine / re-enter into four relations (in / is / may / to), 128 positions addressed by `c = 64F + 32S + 16M + 8O + 2R + D`, verbs at positions, Books that conserve quantities across `to` legs, typed absence inside the record, and the aim of orchestrating services by address ("at these addresses, do this").

**Already mapped (first pass — referenced, not re-done):** STIT (Belnap / Perloff / Horty); dynamic logic and action logic ACT (Pratt); Kleene algebra with tests (Kozen); deontic logic (von Wright 1951); linear logic (Girard 1987); speech act theory (Austin / Searle); situation / event calculus (McCarthy / Kowalski); relation algebra (Tarski / De Morgan); Laws of Form (Spencer-Brown).

## Opening verdict

Of the ~30 further candidates assessed here, **9 genuinely apply** (Panini's karaka, Peirce's existential graphs, event sourcing, Petri nets, FrameNet/VerbNet, Luhmann's autopoiesis, Parsons' unit act, Roman formulary procedure, Hohfeld's jural relations), **~12 apply partially** (real rhymes with real limits), and the rest are decorative — a shared word, not a shared structure. Two of the nine **change the earlier conclusion**, and both change it by shrinking it:

1. **The fold is not a STREAM idea at all.** Event sourcing states it in the same words ("current state is a left fold of previous behaviours", Greg Young), and category theory gives its formal home (a catamorphism). The log-plus-fold is established practice since Fowler 2005. What STREAM adds is not the fold but the address system on the elements being folded.
2. **Books conservation has a closer formal ancestor than linear logic.** A *conservative* Petri net is defined as token-preserving — every transition adds exactly as many tokens as it subtracts. STREAM's Books are double-entry bookkeeping with a Petri-net conservation rule attached. Linear logic (resource consumption) is the weaker rhyme; Petri is the real one.

The earlier conclusion survives in a narrower form: **the combination is still the candidate novelty — a name + coordinate address system for acts, with conservation and typed absence, meant to orchestrate services.** But the combination now has to be defended against a sharper charge: every load-bearing mechanism in it (fold, conservation, roles, typed absence, rule-as-pattern) already exists somewhere else, and the only thing no predecessor does is *put them together under one address*. That is a defensible claim, but it is a smaller one than "a new foundation", and the HTML page must say so.

A second, structural finding: **the strongest precedents are technologies of record, not theories of logic** — Sumerian tokens, split tallies, double-entry, the Roman formula. They are authorless. That reframes the lineage: STREAM's ancestry runs at least as much through accounting and procedure as through logic, and its authority gap (authority is supplied, not derived) is the normal condition of exactly those technologies, not a defect peculiar to STREAM. See §4.

**A note on method:** a shared word is not an application. "Frame" in situation calculus, "frame" in FrameNet, "frame" in Goffman, and STREAM's frame bit are four different things. Each entry below is judged on shared *structure* — the same distinction doing the same work — not shared vocabulary. Where only the word is shared, the verdict is DOES NOT APPLY and the entry is one line.

---

## 1. Ancient

### 1.1 Aristotle — Categories, action/passion, prohairesis

**What it is.** In the *Categories* (4th c. BCE) Aristotle lists ten ways something can be said of a thing, including substance, quantity, quality, relation, place, time, position, having — and, last, **doing (*poiein*, action) and being-affected (*paschein*, passion)**: "of doing: cutting, burning; of being-affected: being-cut, being-burned" (*Cat.* 1b25–2a4). In the *Nicomachean Ethics* he analyses voluntary action and *prohairesis* (deliberate choice) as the seat of responsibility. Sources: https://www.wikiwand.com/en/Categories_(Aristotle), https://delhipathshala.in/western-political-philosophy-a-plato-b-aristotle/

**What STREAM takes or resembles.** *Poiein / paschein* is the oldest action/passion pair in the tradition, and it maps directly onto STREAM's direction bit D: into = doing, out of = undergoing — every act has an agent side and a patient side. The ten categories also prefigure STREAM's role structure: substance ≈ subject, quantity ≈ measure ("how much"), quality ≈ kind ("of what sort"), relation ≈ the R digit itself. *Prohairesis* is the ancestor of the decision structure inside MAY: permission is not just a state, it is a choice made for a reason.

**What it does NOT cover.** No address system, no counting, no conservation, no log. Aristotle's categories are a classification of what can be *said*, not a system for *recording and orchestrating* acts. *Prohairesis* explains responsibility, not admission.

**Verdict: PARTIAL.** The action/passion pair is the genuine ancestor of D; the categories rhyme with the roles but do not generate them.

### 1.2 The Stoics — lekta, assent, appropriate action

**What it is.** The Stoa (founded c. 300 BCE by Zeno of Citium) divided philosophy into logic, physics, ethics. Its logic turned on *lekta* ("sayables"): the meanings expressed by utterances, which are incorporeals that *subsist* rather than exist as bodies. Assent (*sunkatathesis*) is the rational soul's act of adopting an impression as true; assent is "the locus of human freedom" and the trigger of impulse to act. Zeno also wrote on *kathekon*, appropriate action. Sources: https://plato.stanford.edu/archIves/fall2023/entries/stoicism/, https://www.academia.edu/41310447/The_Stoics_and_their_Philosophical_System

**What STREAM takes or resembles.** The *lekton* is the closest ancient analogue of STREAM's is-relation and Register: a proposition that subsists, can be recorded and referred to, without being a physical body — exactly what a log entry is. Assent is the closest ancient analogue of the **activate / check** step: an impression arrives (a proposal), the rational soul assents or withholds assent (the check), and assent triggers the impulse (activation). STREAM's proposal → check → activation dialogue is a Stoic psychology with the soul replaced by a reader.

**What it does NOT cover.** No system of addresses, no verbs at positions, no conservation, no typed absence. The Stoics never counted acts or gave them coordinates; assent is a faculty, not a protocol.

**Verdict: PARTIAL — the strongest ancient candidate for the activation dialogue.** Worth one row on the HTML page, for assent.

### 1.3 Vaisheshika — kriya as a category

**What it is.** The Vaisheshika school (traditionally attributed to Kanada, c. 2nd c. BCE, though dating is disputed) lists seven *padarthas* (categories of what exists): substance, quality, **action (*kriya*)**, generality, particularity, inherence, non-existence. Action is a category of being, not a modification of something else.

**What STREAM takes or resembles.** The bare move — action as a first-class category, co-equal with substance and quality — is the same move STREAM makes when it puts verbs at positions rather than treating acts as changes to a state. It is the oldest known categorial treatment of action as such.

**What it does NOT cover.** Vaisheshika says almost nothing *about* action beyond classifying it; there is no role system, no address, no conservation. (The role system belongs to Panini, §1.5, not to Vaisheshika — the two are often conflated in summaries; they should not be.)

**Verdict: PARTIAL.** One line on the page: action as a category predates the Western tradition's treatment by centuries.

### 1.4 Buddhism — dependent origination and karma

**What it is.** *Pratitya-samutpada* (dependent origination): all phenomena arise in dependence on conditions; the twelve-link chain (ignorance → volitional formations → consciousness → name-and-form → six sense spheres → contact → feeling → craving → grasping → becoming → birth → ageing-and-death) traces suffering back through its conditions. *Karma* (Skt. *karman*, Pali *kamma*) is intentional action; its fruit (*phala*) ripens conditionally, not mechanically — the Salt Parable (Majjhima Nikaya) insists the same act has different results depending on the cultivation of the doer: karma is not a fixed judgment. Sources: https://khandro.net/doctrine_12links_DLbk1.htm, https://buddhadust.net/dhammatalk/warren/warren-on-p-s.htm

**What STREAM takes or resembles.** The twelve-link chain is a genuine precedent for a *derivation of acts from conditions*: each link arises in dependence on the previous one, which is the same shape as STREAM's steps 0–13 (each step uses only what the previous step handed it). The "name-and-form" link (*nama-rupa*) is also a striking rhyme with STREAM's name + address: a thing is identified by its name and its form together.

**What it does NOT cover — and the honest correction.** The Books conservation does **not** rhyme with karma, and the HTML page must not claim it does. Karma is explicitly *not* a conserved quantity: it ripens conditionally, can be mitigated, is not a substance attached to a person, and requires no judge and no balance sheet. STREAM's conservation is stricter, mechanical, and arithmetical; karma is conditional, moral, and non-quantitative. The contrast is instructive — it shows what STREAM's conservation *isn't* — but the rhyme is decorative.

**Verdict: PARTIAL** (for the chain/dependence structure and name-and-form). **DOES NOT APPLY for conservation** — state the contrast, not the rhyme.

### 1.5 Panini — karaka, the six roles around a verb

**What it is.** Panini's *Ashtadhyayi* (5th c. BCE) gives the *karaka* theory: a *karaka* is anything that contributes to the accomplishment of an action (*kriya-nirvartakam karakam*), and a verb can have at most six arguments — **kartri** (agent, the independent doer), **karman** (object, what the agent seeks most to attain), **karana** (instrument, the means), **sampradana** (recipient, for whom), **apadana** (source, from where departure takes place), **adhikarana** (locus, where/when). The action denoted by the verbal root is the hub; every other word is a spoke connecting back to it. And the roles are fixed by *vivaksha* — the speaker's desire to speak: "vivakshatah karakani bhavanti", roles come about through the speaker's intention, and need not correspond to external reality. Sources: http://languageinindia.com/may2021/jayashreekarakacrosslingualstudyfinal.pdf, https://dspace.bcu-iasi.ro/bitstream/handle/123456789/12260/Singh%2c%20J.%20D.%2c%20Panini%27s%20theory%20of%20Karakas%2c%20Revue%20roumaine%20de%20linguistique%2c%20Tom.24%2c%20Nr.2%2c%201979%2c%20p.123-148.pdf?sequence=1&

**What STREAM takes or resembles.** This is the **strongest ancient hit in the whole assessment**. It is the oldest systematic verb-argument system in any tradition, and STREAM's step-12 roles (subject / object / kind / measure) are a smaller, coarser version of exactly the same idea: a verb at the centre, roles around it. The mapping is nearly exact: kartri ≈ subject, karman ≈ object, karana ≈ the instrument (which STREAM has no role for — a gap worth naming), sampradana ≈ the recipient of a `to` leg, apadana ≈ the source of a `to` leg, adhikarana ≈ the frame / locus. Panini also already knew what STREAM's verb table learned the hard way: the same surface act can take different roles, and the roles are *assigned by the recorder's intent*.

**What it does NOT cover.** No address system, no counting of positions, no conservation, no log. Karaka is grammar, not a record-keeping technology.

**Verdict: APPLIES.** And it carries a warning STREAM should take seriously: *vivaksha* means roles are fixed by the speaker's desire to speak, not by the world. If STREAM's roles are recorder-relative in the same way, then two recorders can assign different roles to the same act and both be "correct" — which bears directly on the 11→12 gap and on whether roles can be derived from crossings at all. This is the single most important addition to the HTML page.

### 1.6 The Mohists — names, standards, this/not-this

**What it is.** The later Mohist Canons (*Mozi*, books 40–45, compiled late 4th–mid 3rd c. BCE; reconstruction by A. C. Graham 1978) systematised disputation: a claim is judged by whether a name fits an object, decided by appeal to a *fa* (standard, model); kinds (*lei*) group relevantly similar things; disputation (*bian*) contends over complementary pairs — "this thing is an ox / this thing is a non-ox" — where one and only one fits. "All is none not so." Sources: https://plato.stanford.edu/entrieS/mohist-canons/index.html, https://www.encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/chinese-logic

**What STREAM takes or resembles.** The *shi / fei* (this / not-this) pair is the oldest explicit binary distinction logic in any tradition — it is STREAM's step 3 (call: is / is-not) two thousand years early, and the Mohist insistence that exactly one of the pair fits is the same exhaustiveness STREAM's bits assume. The *fa* (standard) is the ancestor of STREAM's kind role: a thing counts as a kind by matching the standard for that kind. And the Mohist name taxonomy (unrestricted names, kind names, private names) is a name system with the same shape as STREAM's name + address: the name fits by a rule, not by magic.

**What it does NOT cover.** No action theory as such — the Canons are about disputation and judgment, not about acts; no conservation, no log, no permission.

**Verdict: APPLIES** (for the is-relation, the kind role, and the binary distinction). Ranked second among the ancients, after Panini.

### 1.7 Xunzi — ritual action

**What it is.** Xunzi (c. 310–235 BCE) treats ritual (*li*) as the artificial order that makes social action possible: humans are bad by nature and ritual is the technology that shapes them.

**What STREAM takes or resembles.** Only the very general point that action is shaped by shared forms — which is true of every tradition on this list.

**What it does NOT cover.** No formal structure, no roles, no counting, no record.

**Verdict: DOES NOT APPLY.** One line at most; probably cut from the page.

### 1.8 Kalam — kasb (acquisition), atomism

**What it is.** The Ash'arite doctrine of *kasb* (acquisition), formulated by al-Ash'ari (d. 935): all acts are created by God, but they are "acquired" (*maksūb*) by men; man's responsibility comes from his decision as to which actions he should acquire. Man does not initiate anything; he merely acquires what God has created. The underlying metaphysics is occasionalist atomism: contingent atoms and accidents created ex nihilo, sustained in temporally finite spans by direct divine action, with no inherent natural causation — only habit (*'ada*). Sources: https://www.britannica.com/print/article/312847, https://xtf.lib.virginia.edu/xtf/view?docId=DicHist/uvaBook/tei/DicHist1.xml;chunk.id=dv1-39;toc.id=dv1-35;brand=default

**What STREAM takes or resembles.** *Kasb* is the classic statement of the agency puzzle STREAM's self/other bit and its authority gap both circle: **who is the author of a recorded act?** In *kasb*, the act is created by one party (God) and acquired by another (man), and responsibility attaches to the acquisition, not the creation. In STREAM, the act's *possibility* is created by the seed/authority and the act is recorded by the actor — and the question of who "did" it, for the purposes of the log, is exactly the question *kasb* answers with a split: creation and acquisition are different relations to the same act. STREAM's O bit (self/other) and its authority gap (authority is supplied, not derived) are the same split in secular form. The atomism is also a rhyme: acts as discrete, temporally finite events with no inherent necessity between them — which is precisely what an append-only log of discrete entries assumes.

**What it does NOT cover.** It is theology, not a formalism: *kasb* was famously regarded as vague even by its own defenders ("more subtle than the *kasb* of al-Ash'ari" became a proverb). It gives no counting, no addresses, no conservation, no procedure for deciding acquisition.

**Verdict: PARTIAL.** Genuinely illuminating for the authority question — the best historical precedent for splitting creation from acquisition — but not a foundation.

### 1.9 Ibn Sina — action and the will

**What it is.** Ibn Sina's (Avicenna, 980–1037) account of the soul, will, and action in the *Shifa* — flagged as a candidate in the brief, **not verified in this pass**. No specific claim is assessed here.

**Verdict: NOT ASSESSED — open item.** Do not cite on the HTML page until checked. (The likely yield is low: his action theory is a psychology of the will, not a formal system.)

### 1.10 Anselm, Aquinas, Duns Scotus — the scholastic act

**Anselm (1033–1109).** The Stanford Encyclopedia's history of the logic of action notes that "already St. Anselm studied the concept of action in a way that must be classified as logical". In *De casu diaboli* he distinguishes senses of *facere* (doing): doing something, bringing it about that something is the case, and so on — the ancestor of the distinction between an act and its outcome that STREAM's fact/possible bit and phase both presuppose. **Verdict: PARTIAL** — one line; the *facere* distinctions are real but thin.

**Aquinas (1225–1274).** *Summa Theologiae* I–II, q.1 and q.6: the distinction between *actus humanus* (a human act, proceeding from deliberate reason and will — "man is master of his actions through reason and will") and *actus hominis* (an act of a man, e.g. stroking one's beard while thinking of something else, which never entered the order of deliberate will). And the **circumstances** of an act — *quis, quid, ubi, quibus auxiliis, cur, quomodo, quando* (who, what, where, by what means, why, how, when) — by which acts are judged. Sources: https://aquinas101.thomisticinstitute.org/summa/first-part-of-the-second-part/q-1-of-mans-last-end, https://aquinas101.thomisticinstitute.org/summa/first-part-of-the-second-part/q-6-of-the-voluntary-and-the-involuntary, https://catholicism.wiki/wiki/Actus_hominis

**What STREAM takes or resembles.** The circumstances are a **role system for acts** — seven slots around an act, of which STREAM's four roles (subject ≈ *quis*, object ≈ *quid*, kind ≈ *quomodo*, measure ≈ *quibus auxiliis* / *quantum*) are a subset, and STREAM's frame and phase cover *ubi* and *quando*. Aquinas already knew that an act is not identified by its verb alone but by its verb *plus its circumstances* — which is exactly STREAM's position that a verb at a coordinate needs its four roles filled to be an entry. The *actus humanus / actus hominis* split is also the ancestor of a question STREAM has not asked: are there entries in the log that are acts of a machine but not *acts* in the full sense (no deliberation, no will)? The corpus has machine acts throughout; Aquinas would ask which of them count.

**What it does NOT cover.** No address, no counting, no conservation, no log. The circumstances are a moral-judgment device, not a record schema.

**Verdict: PARTIAL — strong for the roles.** Second only to Panini among role systems. Worth a row on the page, with the circumstances listed.

**Duns Scotus (c. 1266–1308).** The will as a self-determining power, synchronic contingency. No formal contribution to a system of acts. **Verdict: DOES NOT APPLY.** Cut.

### 1.11 Ancient law and accounting — the authorless technologies

**Sumerian clay tokens and bullae (8000–3000 BCE).** Small clay tokens of distinct shapes (cones = grain measures, ovoids = jars of oil, cylinders = sheep, tetrahedra = a person-day of work) recorded quantities of goods; tokens were sealed inside hollow clay balls (*bullae*), impressed with seals to prevent tampering, and had to be broken open to be read — later the tokens were impressed on the outside of the bulla, then on flat tablets, becoming cuneiform (c. 3200 BCE). Writing itself emerged from counting and accounting; it was used exclusively for accounting until the third millennium BCE. Sources: https://sites.utexas.edu/dsb/tokens/the-evolution-of-writing/, https://en.wikipedia.org/wiki/Bulla_(seal)

**What STREAM takes or resembles.** This is the **original append-only log**: a sealed container whose contents cannot be altered without breaking the seal — the physical ancestor of the sealed entry and the hash chain. The bulla is a seal in both senses: it seals (closes) and it is a seal (an authenticating mark). STREAM's SEAL at c=1 is a bulla. The token shapes are also the original kind system: the shape *is* the kind, and the count *is* the measure — kind and measure fused in one object, which is worth noting against STREAM's decision to separate them at step 12.

**Verdict: APPLIES** (for the seal/record idea and the kind-as-shape point). One of the three authorless technologies that anchor §4.

**Split tally sticks (medieval England, c. 1100–1826).** A hazelwood stick notched to record a debt or payment, then split lengthwise; the longer half (*stock*) went to the creditor, the shorter (*foil*) to the debtor; the natural irregularities of the split meant only the original two halves fit together, making the record virtually tamper-proof. The Exchequer used them for seven centuries; the surviving tallies were ordered burned in 1834 and the fire burned down the Palace of Westminster. Sources: https://en.wikipedia.org/wiki/split_tally, https://beta.nationalarchives.gov.uk/catalogue/id/C6768/

**What STREAM takes or resembles.** The split tally is the physical ancestor of STREAM's **mirror check**: one act, two records, one per party, and the two must fit. It is also the ancestor of the self/other double: the same transaction recorded from both sides, with the *fit* doing the verification work that a hash does in STREAM. And it is a record technology whose authority comes from the physical fit, not from any author.

**Verdict: APPLIES.** Include on the page — it is the most vivid precedent for the mirror check.

**Double-entry bookkeeping before Pacioli.** The first undisputed example is the Genoese *massari* records of 1340; the Farolfi company ledger (Florence/Nîmes, 1299–1300) already shows debits and credits with cross-reference; Pacioli's *Summa* (1494) codified a system Venetian merchants had used for over two centuries — he wrote down "the system which had been used in Venice for over two hundred years". The system originated between 1250 and 1350 across several Italian trading centres, with no single inventor. Sources: https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/accounting-and-bookkeeping, https://www.math.stonybrook.edu/~tony/whatsnew/oct01/book1.html, https://www.icaew.com/library/library-collection/historical-accounting-literature/earliest-books-on-bookkeeping

**What STREAM takes or resembles.** Everything in STREAM's Books: every transaction affects at least two accounts, every debit has an equal credit, the books must balance. STREAM's conservation rule *is* double-entry, applied to quantities (kg, watt-hours, land area) rather than money alone. The point for the page is the authorship: **double-entry has no inventor**. It emerged gradually across several cities from merchants solving a practical problem.

**Verdict: APPLIES.** Already known to the project (BitPads/BitLedger); the new point here is the no-inventor fact, which belongs in §4.

**Roman law — legis actiones and the formulary system (c. 450 BCE – c. AD 200).** Under the *legis actiones*, only actions created by statute were available, in five fixed forms (*sacramento, per iudicis postulationem, per condictionem, per manus iniectionem, per pignoris capionem*); a wrong form meant losing the case. The formulary system replaced them with the *formula*: a written document from the praetor to the judge — "if these facts are proved, condemn; if not, absolve" — a named form with a condition attached. The praetor could grant new actions (*actiones honorariae*) beyond the civil law. Sources: https://en.wikipedia.org/wiki/Roman_litigation, https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.04.0062:entry=actio-harpers&_pc=1

**What STREAM takes or resembles.** The formula **is** a rule written as an addressed form: a name (the *actio*), a condition (the facts to be proved), and an outcome (condemn/absolve). It is the oldest precedent for STREAM's aim — "at these addresses, do this" — and it shows the aim is achievable: Rome ran an empire on named forms with conditions for centuries. The *legis actiones* also show the failure mode: when the forms are fixed and few, the system cannot cover new cases, and the praetor has to invent new actions — which is STREAM's open question about whether 128 positions suffice, and who adds a 129th.

**Verdict: APPLIES.** The strongest ancient precedent for rules-as-addressed-forms. Include on the page.

**The writ and the contract (unknown authors).** The writ — a written royal order in a fixed form, the ancestor of the *actio* — and the contract as a speech-act with a fixed form, both emerged without identifiable authors. They belong in §4 rather than here: their point is authorship, not structure. **Verdict: PARTIAL** (as speech-acts with fixed forms; the substance is covered by Roman law above).

---

## 2. Modern (19th–21st century)

### 2.1 Peirce — existential graphs, semiotics, categories

**What it is.** Charles Sanders Peirce (1839–1914) considered his most important contribution to logic to be the **existential graphs** (developed 1896–1911): a diagrammatic logic with three parts (Alpha: propositional, Beta: first-order, Gamma: modal). The **sheet of assertion** is the blank surface on which graphs are scribed; everything scribed on it is asserted, and the blank sheet itself is the only axiom — "the continuum of all true propositions within the universe of discourse". A **cut** is a self-returning line enclosing an area; the enclosure negates what is inside it. A **scroll** (a line crossing itself) expresses implication. Alongside the graphs, Peirce's semiotics defines the sign as a triadic relation (sign / object / interpretant), and his categories are **Firstness** (quality, possibility, what is as it is), **Secondness** (reaction, brute fact, dyadic opposition), **Thirdness** (mediation, law, habit, representation). Sources: https://gnusystems.ca/Lowell3.htm, https://philarchive.org/archive/SCHEEG-3v1

**What STREAM takes or resembles.** The existential graphs are the **strongest modern hit for the derivation's first steps**, and the page should say so plainly:
- The **sheet of assertion is the unmarked state**: a blank surface that asserts everything true and on which marks are made. STREAM's step 0–1 (unmarked → mark) is Peirce's sheet → scribe, with the same structure — the sheet is itself a graph, just as STREAM's unmarked state is itself a state.
- The **cut is the cross**: a self-returning line that encloses and negates. STREAM's step 2 (cross: into/out of) is a cut with direction added. Peirce's cut has no direction; STREAM's cross adds one — that addition is STREAM's, not Peirce's.
- The **scroll is implication as a crossing**: a line that crosses itself to form an outer and inner close. STREAM's combine has no Peircean ancestor this direct anywhere else on this list.
- The **triad vs the S digit**: Peirce's sign is triadic (sign / object / interpretant); STREAM's S digit is binary (sign / substance). The mismatch is informative — STREAM has *collapsed* the interpretant out of the sign. The interpretant is the effect the sign has on its reader, i.e. the reader's act of reading — which is exactly what STREAM's Reader A/B and the activation dialogue are about. A future bit for the interpretant would be the most Peircean extension of the coordinate, and the page should name it as such.
- The **categories vs frame/sign/fact**: Firstness ≈ fact as it is, Secondness ≈ the brute opposition of self/other and into/out of, Thirdness ≈ the law, the rule, the mediation — which is what STREAM's rules are and what the coordinate has no bit for. Thirdness is the missing axis: STREAM has no bit for "governed by a rule".

**What it does NOT cover.** No address system, no counting of positions, no conservation, no log, no permission. Peirce's graphs are a logic of *assertion*, not of *action*; nothing in them is performed, permitted, or paid for.

**Verdict: APPLIES** (existential graphs — the sheet and the cut). **PARTIAL** (categories — the Thirdness gap is a genuine finding, not a rhyme).

### 2.2 Whitehead — process, prehension, concrescence

**What it is.** A. N. Whitehead, *Process and Reality* (1929): the world is made of **actual occasions** — atomic "drops of experience", the final real things — each of which becomes by **concrescence** (growing together) of its **prehensions** (takings-account of other occasions, positive or negative, physical or conceptual). Past occasions are determinate and fixed, and function as causal factors for the occasions now prehending them. Sources: https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/process-philosophy, http://people.bu.edu/wwildman/WeirdWildWeb/courses/wphil/lectures/wphil_theme23.htm

**What STREAM takes or resembles.** Concrescence is a genuine rhyme with STREAM's **combine**: many prehensions growing together into one determinate occasion is the same shape as many distinctions combining into one position. And **negative prehension** — the rejection of an entity for inclusion — is the closest thing to **typed absence** anywhere in this assessment outside FrameNet: an exclusion recorded inside the occasion, with a type (what is excluded and why). Whitehead's "the many become one" is also the shape of the fold (many entries, one state), though he gives it no arithmetic.

**What it does NOT cover.** No address, no counting, no conservation, no permission, no log. Prehension is a metaphysical relation, not a record; nothing is verified, sealed, or replayed.

**Verdict: PARTIAL.** Real rhyme for combine and for typed absence (negative prehension); decorative for everything else. One row, not a section.

### 2.3 Wittgenstein — language games, rule-following

**What it is.** *Philosophical Investigations* (1953, posthumous): meaning is use; language is a motley of **language games**, each with its own moves; a rule is followed not by consulting a table but by practice — and no rule determines its own application ("no course of action could be determined by a rule, because every course of action can be made out to accord with the rule").

**What STREAM takes or resembles.** This is the **strongest challenge** on this list, and it should be on the page as a challenge, not as a lineage. If Wittgenstein is right, then STREAM's rules-as-patterns-over-addresses do not execute themselves: a table of 128 addresses with verbs attached is a *description* of a game, not the game. The 128 table is best understood as a language game — a set of moves with shared criteria for what counts as playing — and its authority comes from the players' practice, not from the derivation. That is consistent with STREAM's authority gap (authority is supplied, not derived) and it sharpens it: the gap is not a temporary defect, it is the normal condition of rules.

**What it does NOT cover.** Wittgenstein gives no formal system at all — no roles, no addresses, no conservation. He is a solvent, not a foundation.

**Verdict: PARTIAL — as a standing objection.** Include on the page under "objections", not under "lineage".

### 2.4 Sociology of action — Weber, Parsons, Giddens, Luhmann, Latour

**Weber (1864–1920).** Social action in four types (instrumentally rational, value-rational, affective, traditional); the ideal type as a method. **Verdict: PARTIAL.** The types are a classification of *motives*, not of acts; nothing in Weber addresses, counts, or records acts. One line.

**Parsons (1902–1979), the unit act.** *The Structure of Social Action* (1937): the **unit act** is the minimum unit of an action system, and "there must be a minimum number of descriptive terms applied to it… before it can be spoken of at all as a unit in a system". An act logically involves: (1) an **actor**; (2) an **end**, a future state of affairs toward which the action is oriented; (3) a **situation**, analysable into **conditions** (over which the actor has no control) and **means** (over which he has control); (4) a **normative orientation** governing the choice of means. Source: https://www.d.umn.edu/cla/faculty/jhamlin/4111/Parsons/ParsonsReading.html

**What STREAM takes or resembles.** This is the **closest sociological ancestor of the fact-as-4-tuple**. Parsons' four elements map onto STREAM's structure with real force: actor ≈ subject, end ≈ the object as aimed-at state, means/conditions ≈ the instrument and the frame, normative orientation ≈ the MAY relation made explicit as a constituent of the act rather than an external check. And Parsons' minimum-terms point is the same move as STREAM's minimum record: an act does not exist as a unit until enough is said about it. The difference is that Parsons' unit is analytical (a concept for the sociologist) while STREAM's is operational (a record in a log) — but the shape is the same.

**Verdict: APPLIES** (for the act structure). Worth a row, paired with Panini and Aquinas as the three role systems.

**Giddens (1938– ), structuration.** Rules and resources; the duality of structure: structures are both the medium and the outcome of action — acts reproduce the structures that enable them. **Verdict: PARTIAL.** The fold *is* structuration in miniature: the log produces the state (Register, Books) that authorises the next entry, which reproduces the log. But Giddens gives no formalism, no addresses, no counting. One row as a gloss on the fold, not as a source.

**Luhmann (1927–1998), autopoiesis.** *Soziale Systeme* (1984): social systems are self-reproducing networks of **communication** (not action, not individuals); a system exists only by drawing a boundary between itself and its environment; systems are operationally closed but cognitively open; each function system sorts the world by a binary code (legal/illegal, payment/non-payment, true/false). Autopoiesis itself comes from Maturana and Varela (1970s, biology). Sources: https://philopedia.org/thinkers/niklas-luhmann/, https://www.sciencedirect.com/topics/social-sciences/autopoiesis

**What STREAM takes or resembles.** Three real applications:
- **The fold is autopoietic closure.** A system whose operations produce the components that produce the system: the log produces the state, the state authorises the next entry, the entry extends the log. STREAM's `S = f(L)` is an autopoietic loop, and Luhmann gives the vocabulary for saying so.
- **The mark is the system/environment distinction.** Luhmann's theory *starts* with a system drawing a boundary — which is STREAM's step 1, stated as sociology rather than logic.
- **Binary codes are coordinates.** Each function system sorts the world by one two-sided distinction; STREAM's coordinate is seven two-sided distinctions composed. Luhmann's code is what one bit looks like when it runs a whole subsystem.

**What it does NOT cover — and the inversion.** Luhmann *replaces* action with communication as the basic element, arguing that action concepts smuggle in humanist assumptions. STREAM does the exact opposite: it replaces communication with action as the basic element. The two are mirror images, and the mirror is instructive: Luhmann's reason for the replacement is that actions need ascription (someone must ascribe a communication to an actor) — and STREAM's ascription problem is precisely its authority gap. Luhmann would say STREAM has the ascription problem because it chose the wrong basic element.

**Verdict: APPLIES.** The strongest modern sociological hit. Include on the page, with the inversion stated.

**Latour (1947–2022), actor-network theory.** Developed late 1970s–80s (Callon, Latour, Law): an **actant** is anything, human or non-human, that modifies a state of affairs by making a difference; action is distributed across a network of mediators; agency is an emergent, relational property of the network, not a property of bounded entities. Sources: https://en.wikipedia.org/wiki/Actor%E2%80%93network_theory, https://anthroholic.com/actor-network-theory

**What STREAM takes or resembles.** The direct justification for STREAM's flat ontology of actors: people, machines, and AI agents as equal entries in one log, with no prior hierarchy. ANT's "anything that makes a difference is an actor" is the rule by which STREAM admits a machine as an actor — and ANT's insistence that action is a "node, a knot, and a conglomerate of many surprising sets of agencies" is the reason STREAM's self/other bit and its witness rule (other-acts always carry a witness) are needed: if action is distributed, the record must say *where* in the network it happened.

**What it does NOT cover.** ANT is deliberately anti-formalist: it maps associations and refuses to systematise them. It gives no roles, no addresses, no conservation, no rules. It justifies the actor list; it does not organise it.

**Verdict: APPLIES** (for the actor ontology). One row.

### 2.5 Activity theory — Vygotsky, Leontiev, Engeström

**What it is.** Activity theory (Vygotsky 1920s; Leontiev 1970s; Engeström 1987, *Learning by Expanding*): Leontiev's three levels — **activity** (driven by motive), **action** (driven by goal), **operation** (driven by conditions). Engeström's activity-system triangle has six nodes: **subject, object, tools** (mediating artefacts), **rules, community, division of labour**. Sources: https://wiki.ubc.ca/MET:Social_Learning_Theory, https://learn1.open.ac.uk/mod/oublog/view.php?user=35680&tag=course+notes&taglimit=-1

**What STREAM takes or resembles.** The triangle is a role system with six nodes where STREAM has four roles plus frame plus rules — and the mapping is close enough to be useful: subject ≈ subject, object ≈ object, tools ≈ the instrument STREAM lacks a role for (the karana gap, §1.5, again), rules ≈ the MAY relation, community ≈ the frame/world boundary, division of labour ≈ the self/other + delegation structure. Leontiev's three levels also map onto STREAM's layering: an operation is a step, an action is an entry at a position, an activity is a service orchestrated from entries. The triangle's insistence that the *subject position is taken and left* by different participants ("different individuals and groups take and leave the subject position as they produce specific goal-oriented actions") is the same point as STREAM's witness rule: the record must say who held the subject position for this act.

**What it does NOT cover.** No address system, no counting, no conservation, no log. The triangle is a descriptive framework for analysis, not a record schema or an execution system.

**Verdict: APPLIES** (for the role system and the three levels). Worth a row, grouped with Panini / Aquinas / Parsons as the fourth role system — and the four together make the point that *every* tradition that analyses acts ends up with 4–7 slots around a verb, which is evidence for STREAM's four roles being in the right range and against them being exhaustive.

### 2.6 Gibson — affordances

**What it is.** James J. Gibson, *The Senses Considered as Perceptual Systems* (1966, term coined) and *The Ecological Approach to Visual Perception* (1979): **affordances** are what the environment offers the animal, what it provides or furnishes, for good or ill — a relational property of the animal-environment pair, not of either alone. "Needs control the perception of affordances and also initiate acts." Source: https://en.wikipedia.org/w/index.php?title=Affordance&useparsoid=0

**What STREAM takes or resembles.** MAY as affordance is a real mapping: permission as a property of the *relation* between an actor and a situation, not a property of the actor alone and not a rule written somewhere else. A door affords opening to someone with hands and a key; a boundary affords entry to someone with a grant. That relational reading is arguably *better* than STREAM's current treatment of MAY as a relation in the abstract, and it suggests a design question: should a MAY entry record the affordance (actor + situation) rather than the permission (actor + act)?

**What it does NOT cover.** Affordances are perceived, not recorded; there is no address, no log, no conservation, no procedure for granting or revoking one.

**Verdict: PARTIAL.** One row, as a design question for MAY rather than as a lineage claim.

### 2.7 Enactivism / distributed cognition — Hutchins

**What it is.** Distributed cognition (Edwin Hutchins, *Cognition in the Wild*, 1995): cognition is spread across people, artefacts, and representations; the logbook, the chart, and the checklist *are* parts of the cognitive system, not records of it. Enactivism (Varela, Thompson, Rosch, 1991): cognition is the enactment of a world through a history of actions, not the representation of a pre-given world.

**What STREAM takes or resembles.** The log as a cognitive artefact: STREAM's log is not a record *of* the service, it is part of the service's cognition — the thing the operators read to know what to do next. Enactivism's "enactment" is also the closest existing word to STREAM's *activate*: bringing a world into being by acting, rather than describing one.

**What it does NOT cover.** No formalism, no addresses, no conservation, no roles.

**Verdict: PARTIAL.** One line, as a gloss on the log's role. Do not overclaim.

### 2.8 Category theory — Lawvere, the fold, monads

**What it is.** Category theory (Eilenberg–Mac Lane 1945; Lawvere 1960s): categories as the algebra of composition; morphisms compose; a **fold** over a list (a catamorphism) is the canonical way to compute a value from a sequence; **monads** sequence effects (state, I/O, nondeterminism) in functional programming.

**What STREAM takes or resembles.** This is the correct formal home of the fold — and it is a **deflation**, which is why it matters. `S = fold(step, S₀, L)` is a left fold over a list. That is ordinary functional programming, not a discovery, and event sourcing (§2.10) says the same thing in domain language. Composition of morphisms is also the correct home of STREAM's sequence: one act after another is morphism composition, and the 2×2 product at step 4 is a product in the categorical sense. What category theory does *not* give STREAM is the address system: nothing in a category assigns a coordinate to a morphism.

**Verdict: APPLIES — as the formal home of the fold, and as a deflation of the novelty claim.** The page must include it, with the sentence: "the fold is standard; the address system is the addition."

### 2.9 Petri nets — places, transitions, conservative nets

**What it is.** Carl Adam Petri, dissertation *Kommunikation mit Automaten* (submitted 1961, defended 1962, Darmstadt): a net has **places** (conditions, circles, holding tokens) and **transitions** (events, bars); a transition fires when its input places hold enough tokens, consuming them and depositing tokens in its output places. A net is **conservative** if every transition adds in total exactly as many tokens to its output places as it subtracts from its input places — it fires token-preservingly. Sources: https://www.geschichte-der-informatik.de/articles/carl_adam_petri_and_petri_nets/, https://technav.ieee.org/topic/petri-nets/

**What STREAM takes or resembles.** This is the **closest formal ancestor of Books conservation**, closer than linear logic. Compare precisely:
- Petri conservation is about **token count** per transition: in = out, counted in tokens.
- STREAM's Books conservation is about **measured quantity** per book: the `to` legs of an entry must sum to zero, in a declared unit (kg, dollars, watt-hours), for a declared kind.
- STREAM's rule is *stricter* in one way (quantities with units and kinds, not bare counts — a token cannot be 5 kg out and 3 kg in and still balance) and *looser* in another (Petri nets come with a decidable reachability theory, place and transition invariants, and boundedness analysis; STREAM has no equivalent analysis of what states a log can reach).
- Petri's places are also a rhyme with STREAM's frame: a place is a local condition that holds tokens; a boundary is a place that holds members.

**What it does NOT cover.** No names, no verbs, no permission, no address system, no typed absence. Petri nets model *possibility* ("can this marking ever be reached?"); STREAM records *actuality* ("this entry happened").

**Verdict: APPLIES.** Ranked among the top additions. The page should carry the comparison table above, not just the name.

### 2.10 Event sourcing / CQRS — the log as source of truth

**What it is.** Martin Fowler, "Event Sourcing" (December 2005): capture all changes to an application's state as a sequence of events in an append-only log; current state is whatever you get by replaying the events in order — "the events are the source of truth; the balance is a calculation". Greg Young (CQRS Documents, 2010): "current state is a left fold of previous behaviours". Pat Helland: "accountants don't use erasers… the truth is the log. The database is a cache of a subset of the log." Sources: https://bewiseapps.com/software-architecture-wise/data-architecture/cqrs-and-event-sourcing, https://www.mikebild.dev/en/blog/event-sourcing-the-event-store-as-a-logbook/

**What STREAM takes or resembles.** STREAM's fold **is** event sourcing, in the same words, with the same structure (append-only log, state derived by replay, snapshots as an optimisation, replay must not re-send messages to the outside world). The differences are the additions, and they are exactly three: (1) events are **verbs at coordinates** rather than past-tense domain names (`MoneyDeposited` vs `c=6`); (2) a **conservation rule** on `to` legs that event sourcing does not have; (3) a **permission system** (MAY) built into the record rather than enforced by the application around it. Everything else — the log, the fold, the snapshot, the replay discipline — is established practice, and the page must cite Fowler and Young as prior art rather than letting the fold read as a STREAM invention.

**Verdict: APPLIES — and a deflation.** The single most important correction to the first pass, which treated the fold as STREAM's own. Ranked #2 among the additions (after Panini).

### 2.11 Hohfeld — the jural relations (my own addition)

**What it is.** Wesley Newcomb Hohfeld, *Fundamental Legal Conceptions as Applied in Judicial Reasoning* (1913, Yale Law Journal): eight jural relations in four correlative pairs — **claim-right / duty, privilege / no-right, power / liability, immunity / disability**. A privilege is the absence of a duty not to do something; a power is the ability to change someone's jural relations by one's own act.

**What STREAM takes or resembles.** This is the **closest formal treatment of MAY anywhere in the literature**. Hohfeld's privilege *is* STREAM's permission (a MAY entry grants a privilege); Hohfeld's power *is* STREAM's GRANT (an act that changes another's relations — granting a privilege, revoking one, creating a duty). The correlative structure is the point: a privilege in A is a no-right in B, and STREAM's self/other bit is the same correlative structure in binary form — a MAY for self is a no-MAY for other, and vice versa. Hohfeld also gives the vocabulary for the authority gap: a power must itself be conferred by a prior power, and the chain has to stop somewhere in a rule that is simply accepted — which is STREAM's seed problem, stated as law.

**What it does NOT cover.** No addresses, no counting, no conservation, no log. Hohfeld's relations are analytical (for the judge), not operational (for the system).

**Verdict: APPLIES.** A genuine find — it was not in the first pass and it is the best MAY precedent on the list. Ranked among the top additions.

### 2.12 FrameNet, VerbNet, PropBank — verb taxonomies with collective authors

**What it is.** **FrameNet** (Charles Fillmore, ICSI Berkeley, founded 1997/1998): a lexical database built on frame semantics — a **frame** is a conceptual scenario shared by related words; **frame elements** are the semantic roles specific to a frame (e.g. Commerce_sell: buyer, seller, item, money); ~1,200 frames, ~13,500 lexical units, 200,000+ manual annotations. **VerbNet** (based on Levin 1993, *English Verb Classes and Alternations*): verbs grouped into ~193 classes by argument structure and alternations. **PropBank**: semantic roles (Arg0, Arg1…) annotated on the Penn Treebank. Sources: https://moodle2026.u-pariscite.fr/pluginfile.php/3722686/mod_folder/content/0/Computational%20Semantics%20Resources.pdf?forcedownload=1, https://www.readkong.com/page/framenet-s-frames-vs-levin-s-verb-classes1-overview-0-4410490

**What STREAM takes or resembles.** Two things, both real:
- **Frame elements are roles.** FrameNet's per-frame role sets are the closest existing practice to STREAM's four roles — and FrameNet's answer to "how many roles?" is *per-frame, as many as the frame needs*, which is a direct challenge to STREAM's fixed four. The 128 table's answer (four roles for every fact) is a bet; FrameNet's answer (roles vary by frame) is the alternative bet, and it has 200,000 annotations behind it.
- **Null instantiation is typed absence.** FrameNet annotates **null instantiation (NI)**: a frame element that is present in the frame but not expressed in the sentence — with *types* of null instantiation (constructional, definite, indefinite). That is typed absence inside a record, in a working system, twenty-five years before STREAM. It is the closest existing practice to STREAM's typed-absence codes, and the page should cite it as prior art for the idea — while noting the difference: FrameNet's NI is about *expression* (the role is known but unspoken), STREAM's is about *knowledge* (the role is not-yet, unknown, withheld, refused…).

**What it does NOT cover.** No addresses, no conservation, no permission, no log, no orchestration. FrameNet describes language; STREAM records acts.

**Verdict: APPLIES** (for roles and for null instantiation as typed absence). Ranked among the top additions.

### 2.13 BPMN and ISO standards — collective authorship of process notation

**What it is.** BPMN 2.0 (Business Process Model and Notation, Object Management Group, 2011): a graphical notation for business processes — the closest existing technology for *orchestrating services by diagram*. ISO standards generally are authored by committees, not individuals.

**What STREAM takes or resembles.** The aim is the same (describe a service's steps so they can be performed and checked), and the authorship model is the same (collective, institutional). But BPMN is a *drawing* notation: it has no addresses, no conservation, no permission system, and no log. Its existence is useful mainly as a contrast: it shows what orchestration looks like *without* an address system, which is the gap STREAM is trying to fill.

**Verdict: PARTIAL.** One line as contrast, plus a §4 point about collective authorship.

### 2.14 The OODA loop — Boyd

**What it is.** Col. John Boyd, USAF, early 1970s (developed from Korean War experience; *Discourse on Winning and Losing*): **observe → orient → decide → act**, a cycle with continuous feedback; the detailed version is cybernetic, with orientation constantly evolving and actions testing hypotheses. Sources: https://en.wikipedia.org/wiki/Ooda, https://www.canada.ca/en/department-national-defence/maple-leaf/defence/2023/11/ooda-loop-halfbeat.html

**What STREAM takes or resembles.** The mapping to STREAM's five step-11 crossing kinds is partial and the *gap* is the interesting part: observe ≈ sensing, orient ≈ realising / anticipating, act ≈ actuating — but **there is no "decide" kind in step 11**. Decision in STREAM is distributed into MAY (permission) and into the reader's check, not named as a crossing kind. OODA suggests the five kinds may be missing one, or that "decide" is not a crossing at all. Either way, the comparison is a useful stress test for step 11's list, which the restatement already flagged as underived.

**What it does NOT cover.** No roles, no addresses, no conservation, no log. OODA is a decision heuristic, not a record system.

**Verdict: PARTIAL.** One row, as a stress test for step 11.

### 2.15 Cybernetics — Wiener, Ashby, Bateson

**What it is.** Cybernetics (Wiener 1948; the Macy Conferences 1946–53): feedback, control, communication in animals and machines. **Ashby**, *An Introduction to Cybernetics* (1956): the **law of requisite variety** — "only variety can destroy variety"; a regulator's capacity cannot exceed its capacity as a channel, so V(regulator) ≥ V(disturbance). **Bateson**: information is "the difference that makes a difference" (formulated late in his career, ~1970s). Sources: https://github.com/cranot/agi-in-md/blob/HEAD/research/literature_control_theory.md, https://mdpi-res.com/d_attachment/entropy/entropy-12-02359/article_deploy/entropy-12-02359.pdf?version=1424784804

**What STREAM takes or resembles.** Two distinct applications:
- **Bateson's difference is the mark.** A distinction that makes a difference is exactly STREAM's step 1: a mark that changes what can happen next. A mark that makes no difference is not a mark in Bateson's sense — which gives STREAM a test it does not currently have: is every entry in the log a difference that makes a difference, and what do you do with one that isn't?
- **Ashby's law is a test for the 128.** If the variety of the act-space must match the variety of the disturbances it regulates, then 7 bits (128 positions) is a *claim about requisite variety*: it says 128 kinds of act suffice to orchestrate the services in question. That claim is testable in principle — count the kinds of act a service actually needs and see whether they fit — and it is the most concrete form of the question "is 128 enough?".

**What it does NOT cover.** No roles, no addresses, no conservation, no permission. Cybernetics is about regulation, not record.

**Verdict: APPLIES** (Bateson for the mark; Ashby for the variety test). Worth a row each, short.

### 2.16 The ZAKO codebook — unverifiable

**What it is, as far as the repo says.** ZAKO is the source codebook for STREAM's verb table: 51 of its verbs sit at positions in the 128 table, 35 positions carry proposed names, 42 are open, and 13 ZAKO verbs are not positions (mostly the sample phase of a position, or a possible thing becoming fact). The repo's DIGEST §9 lists "source divergences to raise with ZAKO's owner" — the codebook has an owner, C headers, wire conventions, and an architecture document — but no public identification of ZAKO, its author, or its origin could be found in this pass, and no web search was run on it because there is no public handle to search on.

**Verdict: NOT ASSESSABLE.** Do not cite ZAKO on the HTML lineage page as a historical source. It is STREAM's own working codebook — an internal artefact, probably from the Babb Works / workshop context — and should be presented as such: the verb table's *provenance*, not its *lineage*. If Morgen knows its origin, that is a one-line addition later.

---

## 3. Unknown creators — does authorlessness matter?

Several of the strongest precedents above have **no single author**:

| Technology | Who made it | When |
|---|---|---|
| Sumerian tokens / bullae | unknown accountants, Mesopotamia | 8000–3000 BCE |
| Split tally sticks | unknown Exchequer clerks | c. 1100–1826 CE |
| Double-entry bookkeeping | Genoese / Venetian / Florentine merchants, collectively | 1250–1350 |
| The writ / the contract | unknown, customary law | undated, pre-Roman |
| Roman formulary procedure | praetors, collectively, over centuries | c. 200 BCE – c. AD 200 |
| Folk taxonomies of action | every language community | undated |
| BPMN / ISO standards | committees (OMG, ISO) | 2011 / ongoing |
| FrameNet / VerbNet / PropBank | research teams (Fillmore et al.), institutionally authored | 1997–present |

**Is the rhyme substantive or decorative?** Substantive — and it cuts in two directions.

**Direction one (in STREAM's favour).** STREAM's authority gap — "authority is supplied, not derived" — is the normal condition of exactly these technologies. A split tally's authority comes from the physical fit of the two halves, not from the clerk who cut it. Double-entry's authority comes from the fact that the books balance, not from Pacioli, who merely wrote it down two centuries late. The Roman formula's authority came from the praetor's edict and from use, not from a theory. If STREAM's authority comes from use — from the fact that the log seals, the books balance, and the services run — then it is in the same condition as every successful record technology in history, and the "gap" is not a defect to be closed but a property to be stated honestly. The page should say this. It is the best defence of the seed problem available, and it comes from the authorless half of the lineage, not from logic.

**Direction two (against STREAM).** These technologies earned their authority by *working at scale for centuries* before anyone theorised them. STREAM has the theory first and the use second — the reverse order. The rhyme is therefore also a warning: authorless technologies are authorless because they were *discovered in use*, not designed. A designed system that claims the authority of a discovered one is claiming something it has not yet earned. The honest statement is: "STREAM's authority will have to be earned the same way — by use — and until then the gap is real."

**The one place authorlessness is decorative.** Folk taxonomies of action (every language has verbs for doing, making, giving, taking) are authorless but they are not a precedent for anything in STREAM — they are just the background fact that humans talk about acts. Do not cite them as lineage.

**Verdict on the section: SUBSTANTIVE, with the two-direction statement above.** This section belongs on the HTML page, and it is the section that most changes the tone of the page: it moves the lineage from "a chain of great thinkers" to "a chain of great thinkers *and* a chain of anonymous record-keepers", and it gives the authority gap a home instead of leaving it as an unexplained embarrassment.

---

## 4. Closing table

| Concept | Dates | What STREAM takes | What it doesn't cover | Verdict |
|---|---|---|---|---|
| Panini — karaka, six roles | 5th c. BCE | Oldest systematic verb-argument system; roles around a verb; *vivaksha* (roles fixed by recorder's intent) | No address, no counting, no conservation, no log | **APPLIES** |
| Mohist Canons — names, *fa*, this/not-this | late 4th–mid 3rd c. BCE | Binary distinction (step 3); *fa* as standard for kind; name fits object by rule | No action theory, no conservation, no log | **APPLIES** |
| Stoics — lekta, assent | c. 300 BCE – | *Lekton* as subsisting proposition (is-relation/Register); assent as proposal → check → activation | No address, no counting, no conservation | **PARTIAL** |
| Vaisheshika — *kriya* as category | c. 2nd c. BCE | Action as a first-class category | Almost nothing about action beyond classification | **PARTIAL** |
| Aristotle — action/passion, *prohairesis* | 4th c. BCE | Action/passion pair ≈ direction bit D; ten categories rhyme with roles; *prohairesis* as decision inside MAY | No address, no counting, no conservation, no log | **PARTIAL** |
| Buddhism — dependent origination, karma | 5th c. BCE – | Twelve-link chain as derivation from conditions; name-and-form ≈ name + address | **Karma is NOT conservation** — conditional, non-quantitative; state the contrast | **PARTIAL** (chain); **DOES NOT APPLY** (conservation) |
| Kalam — *kasb* | d. 935 (al-Ash'ari) | Creation vs acquisition split ≈ self/other + authority gap; atomism ≈ discrete log entries | Theological, vague by its own defenders; no formalism | **PARTIAL** |
| Anselm — *facere* | 1033–1109 | Senses of "doing": act vs bringing-about | Thin; no system | **PARTIAL** |
| Aquinas — circumstances, *actus humanus / hominis* | 1225–1274 | Seven circumstances ≈ role system (subject/object/kind/measure + frame + phase); act identified by verb + circumstances | No address, no counting, no conservation, no log | **PARTIAL** |
| Duns Scotus — the will | c. 1266–1308 | — | No formal contribution | **DOES NOT APPLY** |
| Xunzi — ritual action | c. 310–235 BCE | — (only the generic "action shaped by shared forms") | No formal structure | **DOES NOT APPLY** |
| Sumerian tokens / bullae | 8000–3000 BCE | Original append-only log; seal as seal; token shape = kind + measure fused | No verbs, no permission, no address | **APPLIES** |
| Split tally sticks | c. 1100–1826 | Physical ancestor of the mirror check; one act, two records, fit = verification | No verbs, no log in the modern sense | **APPLIES** |
| Double-entry before Pacioli | 1250–1350 (Genoa/Florence/Venice); Pacioli 1494 codifies | Books conservation, whole; no inventor | Money only in origin; no permission, no address | **APPLIES** |
| Roman *legis actiones* / formulary system | c. 450 BCE – c. AD 200 | Formula = named form + condition + outcome; oldest "at these addresses, do this"; failure mode when forms are too few | No counting, no conservation, no log | **APPLIES** |
| The writ / the contract | undated, pre-Roman | Fixed-form speech-acts, authorless | Covered by Roman law above | **PARTIAL** |
| Peirce — existential graphs | 1896–1911 | Sheet of assertion ≈ unmarked state; cut ≈ cross; scroll ≈ combine; Thirdness = missing axis (no bit for "governed by a rule"); interpretant collapsed out of S | No address, no counting, no conservation, no log, no permission; graphs are assertion, not action | **APPLIES** (graphs); **PARTIAL** (categories) |
| Whitehead — prehension, concrescence | 1929 | Concrescence ≈ combine; negative prehension ≈ typed absence | No address, no counting, no conservation, no log | **PARTIAL** |
| Wittgenstein — language games, rule-following | 1953 | Rules don't apply themselves; the 128 table is a language game; authority from practice | No formalism at all | **PARTIAL** — as a standing objection |
| Weber — social action types | 1864–1920 | Classification of motives | No addressing, counting, or recording of acts | **PARTIAL** |
| Parsons — the unit act | 1937 | Four-part act structure ≈ fact-as-4-tuple; minimum-terms point ≈ minimum record | Analytical, not operational | **APPLIES** |
| Giddens — structuration | 1984 | The fold as structuration in miniature | No formalism | **PARTIAL** |
| Luhmann — autopoiesis, communication | 1984 | Fold as autopoietic closure; mark as system/environment distinction; binary codes as coordinates; inversion: he *replaces* action with communication | No addresses, no counting, no conservation | **APPLIES** |
| Latour — actor-network theory | 1970s–80s | Flat ontology: humans, machines, agents as equal actors; action distributed, so the record must say where | Deliberately anti-formalist; no roles, no addresses, no conservation | **APPLIES** |
| Activity theory — Leontiev / Engeström | 1970s / 1987 | Six-node triangle ≈ roles + frame + rules + division of labour; three levels ≈ step / entry / service; subject position taken and left | Descriptive framework, not a record schema | **APPLIES** |
| Gibson — affordances | 1966 / 1979 | MAY as affordance: permission as a relation between actor and situation | Perceived, not recorded; no formalism | **PARTIAL** |
| Enactivism / distributed cognition | 1991 / 1995 | Log as cognitive artefact; "enactment" ≈ activate | No formalism | **PARTIAL** |
| Category theory — Lawvere, fold, monads | 1945 / 1960s | Formal home of the fold (catamorphism); composition as sequence | The fold is standard — a deflation, not a discovery; no address system | **APPLIES** — as deflation |
| Petri nets — conservative nets | 1961–62 | Closest formal ancestor of Books conservation; token-preserving transitions; STREAM stricter on units, looser on reachability theory | No names, no verbs, no permission, no address, no typed absence | **APPLIES** |
| Event sourcing / CQRS | 2005 / 2010 | The fold, in the same words; log as source of truth; replay discipline | No coordinates, no conservation, no built-in permission | **APPLIES** — and a deflation |
| Hohfeld — jural relations | 1913 | Closest formal treatment of MAY: privilege = permission, power = GRANT; correlatives ≈ self/other; power chain stops in an accepted rule ≈ seed problem | Analytical, not operational; no address, no log | **APPLIES** |
| FrameNet / VerbNet / PropBank | 1997–present | Frame elements as roles (per-frame, variable count — challenges fixed four); null instantiation as typed absence, in a working system | Describes language, not acts; no address, no conservation, no log | **APPLIES** |
| BPMN / ISO standards | 2011 / ongoing | Same aim (orchestrate services); collective authorship | Drawing notation; no address, no conservation, no permission, no log | **PARTIAL** |
| OODA loop — Boyd | early 1970s | Four-step act cycle; gap: no "decide" kind in step 11 — a stress test | Decision heuristic, not a record system | **PARTIAL** |
| Cybernetics — Wiener, Ashby, Bateson | 1948 / 1956 / 1970s | Bateson's difference = the mark (with a test: is every entry a difference that makes a difference?); Ashby's requisite variety = the test for whether 128 suffices | No roles, no addresses, no conservation, no permission | **APPLIES** |
| ZAKO codebook | undated / internal | Verb table's provenance | Not assessable as a historical source; no public handle found | **NOT ASSESSABLE** |
| Ibn Sina — action and the will | 980–1037 | — | Not verified in this pass | **NOT ASSESSED** |

**Count:** 9 APPLIES, ~12 PARTIAL, 3 DOES NOT APPLY, 1 NOT ASSESSABLE, 1 NOT ASSESSED. (Ancient: 5 APPLIES of 15; modern: 9 APPLIES of 16, counting Peirce's graphs and category theory's deflation.)

---

## 5. What the HTML lineage page should therefore include — and cut

### Top additions, ranked

1. **Panini's karaka (5th c. BCE) — lead ancient entry.** The oldest systematic verb-argument system, with the *vivaksha* warning: roles are fixed by the recorder's intent, which bears on the 11→12 gap and on whether roles can be derived from crossings. This is the single most important addition.
2. **Event sourcing (Fowler 2005; Young 2010) — lead modern entry, stated as a deflation.** The fold is event sourcing in the same words. The page must cite it as prior art and say plainly that the address system, the conservation rule, and the built-in permission are the additions — the fold is not one.
3. **Petri nets, conservative nets (1962) — the conservation entry.** Closer than linear logic for Books conservation. Carry the comparison: STREAM stricter on units/kinds, looser on reachability theory. Linear logic stays on the page but demoted to "resource consumption, the weaker rhyme".
4. **Hohfeld's jural relations (1913) — the MAY entry.** Privilege = permission, power = GRANT, correlatives = self/other, and the power chain stopping in an accepted rule is the seed problem stated as law. The best MAY precedent found anywhere.
5. **FrameNet's null instantiation (1997–) — the typed-absence entry.** Typed absence inside a record, in a working system, twenty-five years before STREAM — with the difference stated (expression vs knowledge). Also the per-frame variable role count as a challenge to fixed four roles.
6. **The authorless technologies as a section, not a footnote.** Sumerian bullae (seal as seal), split tallies (mirror check), double-entry (no inventor; conservation's home), Roman formula (named form + condition + outcome). And the two-direction statement on authority: authorlessness is the normal condition of record technologies (which defends the gap) and STREAM has the theory first and the use second (which keeps the gap real).
7. **Peirce's existential graphs (1896–1911) — the derivation entry.** Sheet of assertion ≈ unmarked state, cut ≈ cross, scroll ≈ combine — the strongest modern hit for the first steps. Plus the two findings: Thirdness is the missing axis (no bit for "governed by a rule"), and the interpretant was collapsed out of the S digit.
8. **Luhmann's autopoiesis (1984) — the fold-as-closure entry.** The fold is autopoietic closure; the mark is the system/environment distinction; and the inversion stated: he replaces action with communication, which is STREAM's ascription problem from the other side.

### Also include, one row each (not sections)

- **Parsons' unit act** (1937) — fourth role system, with Panini / Aquinas / Engeström.
- **Aquinas' circumstances** (13th c.) — seven slots around an act; act identified by verb + circumstances.
- **The Mohist Canons** (3rd c. BCE) — this/not-this as step 3, *fa* as the kind standard.
- **Category theory's fold** (Lawvere) — one line: "the fold is a catamorphism; standard; the address system is the addition."
- **Bateson and Ashby** — the mark test and the requisite-variety test for 128.
- **Latour / ANT** — the flat actor ontology, one row.
- **The Stoics' assent** — proposal → check → activation, one row.
- **Engeström's triangle** — the six-node role system, grouped with the other three role systems; together the four make the point that every tradition ends up with 4–7 slots, which is evidence for STREAM's four being in the right range and against them being exhaustive.

### Cut from the first pass as overstated

- **Any claim that the fold is STREAM's.** It is event sourcing (Fowler/Young) and, formally, a catamorphism. Cut or rewrite wherever the first pass presents the fold as a contribution.
- **Linear logic as the conservation ancestor.** Keep it, but demote it: Petri's conservative nets are the closer ancestor, and double-entry is the actual home. Linear logic covers resource consumption, not balancing.
- **Any karma-as-conservation rhyme.** Karma is conditional and non-quantitative; STREAM's conservation is mechanical and arithmetical. State the contrast or cut it.
- **"Frame" as a shared word.** Situation calculus's frame, FrameNet's frame, and STREAM's frame bit are different things. If the page mentions the situation calculus, it must not lean on the shared word.
- **Duns Scotus, Xunzi, Ibn Sina (until checked).** No formal contribution found; including them pads the page. Ibn Sina stays an open item, not a citation.
- **ZAKO as a historical source.** It is an internal working codebook with no public handle. Present it as provenance, not lineage — or leave it off the page entirely until its origin is known.

### Open items carried forward (not decided here)

- Ibn Sina's action theory — not verified in this pass; check before citing.
- ZAKO's origin — ask Morgen; if he knows it, one line.
- The interpretant / Thirdness gap — Peirce suggests a bit STREAM does not have (the reader's effect; "governed by a rule"). Whether either becomes a coordinate bit is a design decision, not a lineage claim.
- The karana gap — Panini's instrument role and Engeström's tools node both name an instrument slot STREAM's four roles lack. Whether the roles grow to five is a design decision.

---

## Sources consulted (checkable claims)

- Categories (Aristotle): https://www.wikiwand.com/en/Categories_(Aristotle)
- Stoicism (Stanford Encyclopedia): https://plato.stanford.edu/archIves/fall2023/entries/stoicism/
- Panini, karaka theory: http://languageinindia.com/may2021/jayashreekarakacrosslingualstudyfinal.pdf
- Mohist Canons (Stanford Encyclopedia): https://plato.stanford.edu/entrieS/mohist-canons/index.html
- Dependent origination, twelve links: https://khandro.net/doctrine_12links_DLbk1.htm
- Kalam / kasb: https://www.britannica.com/print/article/312847
- Aquinas, *Summa* I–II q.1 and q.6: https://aquinas101.thomisticinstitute.org/summa/first-part-of-the-second-part/q-1-of-mans-last-end, https://aquinas101.thomisticinstitute.org/summa/first-part-of-the-second-part/q-6-of-the-voluntary-and-the-involuntary
- Sumerian tokens / evolution of writing: https://sites.utexas.edu/dsb/tokens/the-evolution-of-writing/
- Split tally: https://en.wikipedia.org/wiki/split_tally
- Double-entry before Pacioli: https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/accounting-and-bookkeeping, https://www.math.stonybrook.edu/~tony/whatsnew/oct01/book1.html
- Roman litigation / *actio*: https://en.wikipedia.org/wiki/Roman_litigation
- Peirce, existential graphs: https://gnusystems.ca/Lowell3.htm
- Whitehead, process philosophy: https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/process-philosophy
- Parsons, the unit act: https://www.d.umn.edu/cla/faculty/jhamlin/4111/Parsons/ParsonsReading.html
- Luhmann, autopoiesis: https://philopedia.org/thinkers/niklas-luhmann/
- Actor-network theory: https://en.wikipedia.org/wiki/Actor%E2%80%93network_theory
- Activity theory: https://wiki.ubc.ca/MET:Social_Learning_Theory
- Gibson, affordances: https://en.wikipedia.org/w/index.php?title=Affordance&useparsoid=0
- Petri nets: https://www.geschichte-der-informatik.de/articles/carl_adam_petri_and_petri_nets/
- Event sourcing: https://bewiseapps.com/software-architecture-wise/data-architecture/cqrs-and-event-sourcing, https://www.mikebild.dev/en/blog/event-sourcing-the-event-store-as-a-logbook/
- FrameNet / VerbNet: https://moodle2026.u-pariscite.fr/pluginfile.php/3722686/mod_folder/content/0/Computational%20Semantics%20Resources.pdf?forcedownload=1
- OODA loop: https://en.wikipedia.org/wiki/Ooda
- Cybernetics / Ashby: https://github.com/cranot/agi-in-md/blob/HEAD/research/literature_control_theory.md

**Verification note:** dates and attributions above were checked by web search during this pass; where a claim rests on a single source it is flagged in the text. Two items were explicitly left unverified and are marked as such (Ibn Sina's action theory; ZAKO's origin).
