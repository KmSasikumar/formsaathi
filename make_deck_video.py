#!/usr/bin/env python3
"""FormSaathi deck (PPTX) + pitch video slides/narration. Run with protocol-03 venv for pptx."""
import os, subprocess, json, base64
HERE = os.path.dirname(os.path.abspath(__file__))
SLIDES = [
 ("FormSaathi", "Understand any form, in your language\nRack It Up 2026 · AI for Everyday India · Solo: Komma Sasikumar Yadav"),
 ("The problem", "Seats, scholarships and jobs are lost on form fields people don't understand:\nannual family income · domicile certificate · correspondence address · CGPA conversion · photo-size rules.\nThe form is in English. The applicant often is not."),
 ("The solution", "Paste the confusing question → plain-language answer in English, Hindi or Telugu,\nplus the documents to keep ready.\nChecklist builder per form type: government job, college, scholarship, bank KYC, private job."),
 ("Dataset-first, built for Adaption", "Knowledge = curated instruction dataset (prompt/completion JSONL, 3 languages).\nDesigned for Adaption Adaptive Data + Invent: improve wording, expand form types and languages,\nexport, drop back in — a data-only upgrade."),
 ("Works where forms are filled", "Fully offline in the browser. No sign-up, no server, no personal data leaves the device.\nLow-end phone + patchy connectivity friendly. Zero-dependency static site."),
 ("FormSaathi", "Fewer rejected forms. More seats, scholarships and jobs reaching the people who earned them.\nLive demo + public repo links in the submission."),
]
def deck():
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    prs = Presentation(); prs.slide_width = Inches(13.33); prs.slide_height = Inches(7.5)
    for title, body in SLIDES:
        s = prs.slides.add_slide(prs.slide_layouts[6])
        bg = s.background.fill; bg.solid(); bg.fore_color.rgb = RGBColor(0x0F,0x17,0x2A)
        tx = s.shapes.add_textbox(Inches(0.7), Inches(0.6), Inches(11.9), Inches(1.2)).text_frame
        tx.word_wrap = True; p = tx.paragraphs[0]; p.text = title
        p.font.size = Pt(44); p.font.bold = True; p.font.color.rgb = RGBColor(0xF5,0x9E,0x0B)
        tx2 = s.shapes.add_textbox(Inches(0.7), Inches(2.2), Inches(11.9), Inches(4.5)).text_frame
        tx2.word_wrap = True
        for i, line in enumerate(body.split("\n")):
            p = tx2.paragraphs[0] if i == 0 else tx2.add_paragraph()
            p.text = line; p.font.size = Pt(24); p.font.color.rgb = RGBColor(0xF1,0xF5,0xF9)
            p.space_after = Pt(14)
    out = os.path.join(HERE, "FormSaathi-RackItUp.pptx"); prs.save(out); print("deck", out)

CHUNKS = [
 "Every year, Indians lose college seats, scholarships and jobs, not on merit, but on form fields they do not understand. Annual family income. Domicile certificate. Correspondence address. The form is in English. The applicant often is not.",
 "FormSaathi fixes that. Paste the confusing question, and get a plain language answer in English, Hindi, or Telugu, plus the documents to keep ready. A checklist builder covers government jobs, college admission, scholarships, bank KYC, and private jobs.",
 "It is dataset first. The knowledge is a curated instruction dataset in three languages, structured for Adaption. Adaptive Data improves the wording, Invent expands form types and languages, and the export drops straight back into the app. A data only upgrade.",
 "And it works where forms are actually filled. Fully offline in the browser. No sign up, no server, no personal data leaves the device. Built solo for Rack It Up twenty twenty six, AI for Everyday India. Fewer rejected forms. More opportunities reaching the people who earned them.",
]
def video():
    from PIL import Image, ImageDraw, ImageFont
    def font(sz):
        for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
            if os.path.exists(p): return ImageFont.truetype(p, sz)
        return ImageFont.load_default()
    titles = ["The problem","The solution","Dataset-first, built for Adaption","Works where forms are filled"]
    bodies = [s[1] for s in SLIDES[1:5]]
    paths = []
    for i,(t,b) in enumerate(zip(titles,bodies)):
        img = Image.new("RGB",(1280,720),(15,23,42)); d = ImageDraw.Draw(img)
        d.text((70,60), t, font=font(52), fill=(245,158,11))
        y=190
        for line in b.split("\n"):
            # wrap crudely
            words, cur = line.split(), ""
            for w in words:
                if len(cur)+len(w) > 62: d.text((70,y),cur,font=font(30),fill=(241,245,249)); y+=44; cur=w
                else: cur = (cur+" "+w).strip()
            if cur: d.text((70,y),cur,font=font(30),fill=(241,245,249)); y+=44
            y+=10
        d.text((70,650),"FormSaathi · Rack It Up 2026 · Komma Sasikumar Yadav",font=font(24),fill=(148,163,184))
        p = os.path.join(HERE,"slides",f"slide{i}.png"); img.save(p); paths.append(p)
    # Sarvam narration, shubh, bulbul:v3 (key never printed)
    key = None
    with open(os.path.expanduser("~/workspace/sarvam/.env")) as f:
        for line in f:
            if line.startswith("SARVAM_API_KEY="): key = line.strip().split("=",1)[1]
    assert key and all(len(c)<=500 for c in CHUNKS)
    audios = []
    for chunk in CHUNKS:  # API allows max 3 inputs per call; one per call is safest
        body = json.dumps({"inputs":[chunk],"target_language_code":"en-IN","speaker":"shubh",
            "model":"bulbul:v3","speech_sample_rate":22050,"enable_preprocessing":True})
        open("/tmp/fs_body.json","w").write(body)
        env = dict(os.environ, SARVAM_KEY=key)
        r = subprocess.run(["bash","-c",'curl -s --retry 3 --max-time 180 -X POST https://api.sarvam.ai/text-to-speech -H "api-subscription-key: $SARVAM_KEY" -H "Content-Type: application/json" -d @/tmp/fs_body.json -o /tmp/fs_resp.json -w "%{http_code}"'],
            env=env, capture_output=True, text=True)
        print("sarvam http", r.stdout)
        audios.append(json.load(open("/tmp/fs_resp.json"))["audios"][0])
    segs = []
    for i,(png,a64) in enumerate(zip(paths,audios)):
        wav = os.path.join(HERE,"audio",f"seg{i}.wav"); open(wav,"wb").write(base64.b64decode(a64))
        seg = os.path.join(HERE,"audio",f"seg{i}.mp4")
        subprocess.run(["ffmpeg","-y","-loop","1","-i",png,"-i",wav,"-c:v","libx264","-tune","stillimage",
            "-c:a","aac","-b:a","128k","-pix_fmt","yuv420p","-vf","fps=30","-shortest",seg],
            check=True, capture_output=True)
        segs.append(seg)
    lst = os.path.join(HERE,"audio","list.txt")
    open(lst,"w").write("".join(f"file '{s}'\n" for s in segs))
    out = os.path.join(HERE,"formsaathi-pitch.mp4")
    subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i",lst,"-c","copy",out],check=True,capture_output=True)
    probe = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size","-of","json",out],
        capture_output=True,text=True)
    print("video", out, probe.stdout)

if __name__ == "__main__":
    deck(); video()
