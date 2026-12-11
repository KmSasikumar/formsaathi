# Rack It Up 2026 — submission package (prepared 11 Dec 2026, hack window 11–13 Dec, deadline 13 Dec 18:00 IST)

Project: **FormSaathi** — theme AI for Everyday India, solo, team kommamani012.
Requirements (Unstop/official site): live deployed link, public code repository,
demo video ≤3 min, presentation PPT/PDF. Judging: working demo 30%, impact 25%,
technical depth 25%, presentation 20%. Code written during event (built 11 Dec).

## Ready in ~/workspace/rack-it-up/
- index.html + app.js + data.js — working offline app (8/8 node tests pass)
- data/form_qa_seed.jsonl — 16-row seed dataset (prompt/completion + hi/te)
- FormSaathi-RackItUp.pptx — 6-slide deck
- formsaathi-pitch.mp4 — 64.3s, 1.22 MB, Sarvam TTS narration (AI-generated, disclose)

## Browser-lane steps remaining (in order)
1. **Adaption run (Best Use eligibility):** adaptionlabs.ai, Google sign-in
   kommamani012@gmail.com (balance 1,748 credits). Build → Improve Data Quality:
   import data/form_qa_seed.jsonl, map prompt/completion, blueprint: "plain-language
   answers for Indian form questions; preserve facts; keep answers short; no
   invented rules". Recipes/rephrase OFF. Run (expect ~1 credit, 30–80 min based
   on Hackyard pilots). Export improved JSONL, save as data/form_qa_adaption.jsonl,
   note run ID. If output degrades facts, keep seed and say so in submission —
   never ship degraded answers. Then update README "Adaption usage" section with
   the real run ID/result before pushing.
2. **GitHub:** create public repo KmSasikumar/formsaathi, push this folder
   (exclude audio/ segment files if large; keep pitch mp4 or link it in Unstop).
3. **Deploy:** Vercel new project from that repo (static, no build command,
   output root), Deployment Protection OFF, verify live URL signed-out:
   search "annual family income" returns answer; checklist renders.
4. **Unstop submit** (event 1777639, team kommamani012): live URL, repo URL,
   video upload formsaathi-pitch.mp4, deck upload FormSaathi-RackItUp.pptx.
   Description: use README summary; state solo, built during hack window,
   Adaption run ID/result truthfully, AI-generated narration disclosure.
   Never claim student status. Screenshot confirmation; report exact text.

## Submission description (paste-ready)
FormSaathi explains any Indian form question — government, bank, job, college —
in plain English, Hindi or Telugu, with the documents to keep ready and a
checklist builder per form type. It is dataset-first: a curated instruction
dataset (prompt/completion JSONL, three languages) structured for Adaption
Adaptive Data/Invent improvement, with instant offline retrieval in the browser —
no sign-up, no server, no personal data leaves the device. Built solo during
Rack It Up 2026. Demo video narration is AI-generated (Sarvam TTS).
