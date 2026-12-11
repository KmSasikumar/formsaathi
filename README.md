# FormSaathi — Understand any form, in your language

**Rack It Up 2026 · Theme: AI for Everyday India · Solo build by Komma Sasikumar Yadav**

Millions of Indians lose seats, scholarships and jobs not on merit, but on form
fields they don't understand: "annual family income", "domicile certificate",
"correspondence address", CGPA conversion, photo-size rules. FormSaathi explains
any form question in plain English, Hindi or Telugu, tells you which documents to
keep ready, and builds a document checklist per form type — instantly, offline,
with no sign-up and no personal data leaving the device.

## How it works

- **Dataset-first design.** The app's knowledge is a curated instruction dataset
  (`data/form_qa_seed.jsonl`, prompt/completion + Hindi/Telugu answers + required
  documents). It is built to be improved and expanded with **Adaption**
  (Adaptive Data / Invent a Dataset): better wording, more form types, more
  languages — then exported and dropped back in as the app's knowledge base.
- **Offline retrieval.** `app.js` ranks dataset entries against the user's
  question in the browser. No server, no API key, no account — it works on a
  low-end phone with patchy connectivity, which is exactly where form-filling
  happens.
- **Checklist builder.** Pick a form type (government job, college admission,
  scholarship, bank KYC, private job) and copy the document checklist before
  starting, so the form does not time out halfway.

## Run it

Open `index.html` in any browser, or serve the folder statically
(`python3 -m http.server`). Tests: `node tests/test_search.js` (8 retrieval
checks). Regenerate data after editing the dataset source: `python3 build_data.py`.

## Adaption usage — run results (11 Dec 2026)

An Adaption **Improve Data Quality** run was completed on 11 Dec 2026:

- **Dataset:** `indian_form_faq_guide` (16 rows)
- **Adapted dataset ID:** `e4934a32-998d-4093-a571-ebfda1245430`
- **Blueprint:** "Plain-language answers for Indian form questions; preserve all
  facts exactly; keep answers short; no invented rules or documents"
- **Settings:** recipes off, hallucination mitigation on
- **Quality:** 6.0 → 6.8 (+13.3%)
- **Cost:** 1 credit (balance after run: 1,747)

**Fact-preservation gate:** a spot-check of the adapted output found drift —
the photo row invented portal size examples that were not in the source. Because
form guidance must never invent rules, the shipped app keeps the curated seed
answers as its knowledge base. The adapted output is kept at
`data/form_qa_adaption.jsonl` for reference and future row-by-row review; only
rows that pass the fact-preservation check will be merged, as a data-only change
(`build_data.py` regenerates `data.js`).

## Stack

Vanilla HTML/CSS/JS (zero dependencies), Python dataset builder, Node tests.
Deploys as a static site on any free hosting.

Answers are general guidance, not legal advice — always confirm against the
official form instructions.
