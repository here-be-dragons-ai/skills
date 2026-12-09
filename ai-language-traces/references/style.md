# Style rules for your own German texts

As of 2026-12-07. Collected from editorial feedback on our own texts (technical documents,
user interfaces, scripts for explainer videos with on-screen text). Examples are in German,
because the rules are about German prose; each comes with an English gloss.

For your own texts it is not enough to remove machine traces. The brief, in the client's own
words: everything should sound good and convincing, professional, with good phrasing and good
German; everything should be explained well; stay neutral. For your own texts the skill is
therefore also a style check against good German expository prose. These rules apply to the
passages to rewrite and to every replacement text.

## 1 Stay neutral

- No judgemental or dramatising particles: *nur noch* ("only ... anymore"), *bloß*,
  *lediglich* ("merely"), *gerade einmal* ("a mere"), *ausgerechnet* ("of all things"),
  *sogar* ("even"), *nicht einmal* ("not even"). They push the reader towards a judgement
  the text does not justify.
  - „Was sie damit tun dürfen, regelt dann nur noch der Vertrag.“ → „… regelt der Vertrag.“
    ("What they may do with it is then only governed by the contract." → "… is governed by
    the contract.")
  - „Die Lizenz gibt es nur noch im Abonnement.“ → „Die Lizenz wird auf ein Abonnement
    umgestellt.“ ("The licence is only available as a subscription now." → "The licence is
    moving to a subscription.")
- Name consequences, do not judge them. Let figures and facts speak; whether something is
  bad, dangerous or acceptable is for the reader or the responsible body to decide.
- No appeals, no "must" directed at third parties, and do not assign responsibility to a body
  the text does not name: „Welche davon tragbar sind, muss die Leitung entscheiden.“ ("Management
  must decide which of these are acceptable.") → the version the client chose: „Was davon
  tragbar ist, ist innerhalb des Unternehmens zu entscheiden.“ ("What is acceptable is to be
  decided within the company.")
- No threat imagery: „bevor sie Schaden anrichten“ ("before they cause damage") → „bevor ein
  Ereignis eintritt“ ("before an incident occurs").

## 2 Explain before you use

- A technical term is introduced before it carries weight, or replaced by what it means.
  Someone who does not know the subject must understand every sentence.
  - „das System, das ihn führt“ ("the system that leads it") → „das System, in dem er
    abläuft“ ("the system in which it runs"), or tie *führend* ("leading", as in system of
    record) to its meaning: „Gültig wird es erst durch die Freigabe im PLM, seinem führenden
    System.“ ("It only becomes valid once released in the PLM, its system of record.")
  - „Hyperscaler“ → „US-Konzern“ ("US corporation"); „an der Anmeldung“ ("at the login") →
    „am Anmeldedienst“ ("at the sign-in service").
- Claims carry their reason: „In der Cloud arbeitet weiter, wer schon angemeldet ist.“
  ("Whoever is already signed in keeps working in the cloud.") → „Weil der
  Verzeichnisdienst fehlt, kann sich niemand mehr bei den Cloud-Diensten anmelden.“
  ("Because the directory service is down, nobody can sign in to the cloud services.")
- Avoid ambiguous words: „Prozesse stehen“ ("processes stand") → „stehen still“ ("come to a
  standstill"); *Fassung* for software → *Version*; "the 3D model" next to a 3D teaching
  model → "the 3D model of a plant".
- Text and image belong together. What the text explains must be visible, and what is
  visible must be explained. A colouring or view the text never introduces does not belong
  in the conclusion.
- One arc runs from opening to conclusion. A section's key sentence says something of its
  own and does not repeat the paragraph.

## 3 Join sentences

- No staccato of short main clauses. Join chopped sentences with the word that names the
  connection: *weil* (because), *damit* (so that), *sodass* (so), *während* (while), *aber*
  (but), *deshalb* (therefore), *und* (and).
  - „Vier Systeme fallen aus. Nach einem Tag stehen 15 Prozesse.“ → „Vier Systeme fallen
    aus, und nach einem Tag stehen 15 Prozesse still.“ ("Four systems fail. After a day 15
    processes stand." → "Four systems fail, and after a day 15 processes come to a
    standstill.")
- Do not create new patterns from `traits.md` while doing so: no contrast figure, no colon
  punchline, no decorative triad, no chain of comma afterthoughts, no dash as a substitute
  for an afterthought (not in a subtitle either).

## 4 Name things precisely

- Replace pale verbs with the fitting one: „was das Unternehmen tut“ ("what the company
  does") → „welche Wertschöpfung das Unternehmen erbringt“ ("what value the company
  creates").
- Use the same word for the same thing everywhere; terms the project has defined are kept.
- Make general words precise where they could be misread: *Büro* ("office") →
  *Büroanwendungen* ("office applications"); a product name such as *Citrix* → „Software für
  den Fernzugriff“ ("remote access software") on first mention.
- Write numbers up to twelve as words, except for measurements and next to larger numbers
  („14 Standorte, 40 Anwendungen und 3 Rechenzentren“); percentages with digits.

## 5 Titles

- Titles for publications (videos, pages, talks) come from the client. Do not invent
  rhetorical titles of your own; a title like „In wessen Hand?“ ("In whose hands?") was
  rejected as odd.
- Titles are short and say what the piece is about. A question as a title only if the text
  answers it.

## 6 On-screen text in videos

- Reading time: at most about 2.8 words per second, counted after subtracting one second for
  the scene title. Shorten scenes that are too full, or give them time from empty scenes;
  the total length stays the same.
- Numbers in the text come from the model or the source and are inserted from there at
  render time.
- Before rendering: export the wording with duration and image description per scene, run
  the script, get an independent reading (step 9), then render and look at still frames.

## 7 Limits when revising

- A replacement text adds no fact and drops none. Where an explanation is missing, it
  explains what is visible or documented anyway.
- Length: at most one fifth longer than the original; titles stay short.
- Tests or checks that compare wording are updated along with the text.
