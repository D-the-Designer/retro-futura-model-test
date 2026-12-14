#!/usr/bin/env python3
"""Build Retro Futura Model Test Whitepaper PDF from logged sources."""
import os, glob
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, Image, PageBreak,
                                NextPageTemplate, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

BASE = os.path.expanduser("~/workspace/skill-tests/retro-futura-family-model-test")
SHEETS = os.path.join(BASE, "firefly-extract/contact-sheets-final")
OUT = os.path.join(BASE, "Retro-Futura-Model-Test-Whitepaper.pdf")

for name, path in [("DejaVu", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
                   ("DejaVu-Bold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
                   ("DejaVu-Oblique", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")]:
    pdfmetrics.registerFont(TTFont(name, path))

INK = colors.HexColor("#1a1a1a"); MUTED = colors.HexColor("#555555")
ACCENT = colors.HexColor("#8a3324"); RULE = colors.HexColor("#cccccc")
HEADBG = colors.HexColor("#222222")

def st(name, **kw):
    d = dict(fontName="DejaVu", fontSize=10, leading=15, textColor=INK, alignment=TA_LEFT)
    d.update(kw); return ParagraphStyle(name, **d)

S = {
 "title": st("title", fontName="DejaVu-Bold", fontSize=30, leading=36, alignment=TA_CENTER),
 "subtitle": st("subtitle", fontSize=13, leading=19, textColor=MUTED, alignment=TA_CENTER),
 "h1": st("h1", fontName="DejaVu-Bold", fontSize=16, leading=21, textColor=ACCENT, spaceBefore=16, spaceAfter=8),
 "h2": st("h2", fontName="DejaVu-Bold", fontSize=12, leading=17, spaceBefore=12, spaceAfter=5),
 "body": st("body", spaceAfter=7),
 "small": st("small", fontSize=8.5, leading=12.5, textColor=MUTED, spaceAfter=5),
 "cell": st("cell", fontSize=8.5, leading=11.5),
 "cellb": st("cellb", fontName="DejaVu-Bold", fontSize=8.5, leading=11.5, textColor=colors.white),
 "plate": st("plate", fontName="DejaVu-Bold", fontSize=13, leading=17, spaceAfter=4),
 "prompt": st("prompt", fontSize=9, leading=13.5, leftIndent=10, spaceAfter=8,
              borderPadding=(0,0,0), textColor=colors.HexColor("#333333")),
}

def P(text, style="body"): return Paragraph(text, S[style])
def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def table(headers, rows, widths):
    data = [[Paragraph(h, S["cellb"]) for h in headers]]
    for r in rows:
        data.append([Paragraph(esc(str(c)), S["cell"]) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), HEADBG),
        ("GRID", (0,0), (-1,-1), 0.4, RULE),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("TOPPADDING", (0,0), (-1,-1), 4), ("BOTTOMPADDING", (0,0), (-1,-1), 4),
        ("LEFTPADDING", (0,0), (-1,-1), 5), ("RIGHTPADDING", (0,0), (-1,-1), 5),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#f5f2ee")]),
    ]))
    return t

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("DejaVu", 8); canvas.setFillColor(MUTED)
    w, h = doc.pagesize
    canvas.drawString(18*mm, 12*mm, "Retro Futura Model Test Whitepaper, December 2026")
    canvas.drawRightString(w - 18*mm, 12*mm, f"Page {doc.page}")
    canvas.restoreState()

def title_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("DejaVu", 8); canvas.setFillColor(MUTED)
    w, h = doc.pagesize
    canvas.drawCentredString(w/2, 12*mm, "Unpublished working document. Nothing in this test was posted publicly.")
    canvas.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm,
                      topMargin=16*mm, bottomMargin=18*mm,
                      title="Retro Futura Model Test Whitepaper",
                      author="D the Designer")
pw, ph = A4; lw, lh = landscape(A4)
doc.addPageTemplates([
    PageTemplate(id="title", frames=[Frame(18*mm, 18*mm, pw-36*mm, ph-36*mm)], onPage=title_footer),
    PageTemplate(id="portrait", frames=[Frame(18*mm, 18*mm, pw-36*mm, ph-34*mm)], onPage=footer),
    PageTemplate(id="landscape", pagesize=landscape(A4),
                 frames=[Frame(14*mm, 16*mm, lw-28*mm, lh-30*mm)], onPage=footer),
])
CW = pw - 36*mm  # content width portrait
story = []

# ---------- Title page ----------
story += [Spacer(1, 42*mm),
          P("Retro Futura", "title"),
          P("Model Test Whitepaper", "title"),
          Spacer(1, 8*mm),
          P("22 style variants across Muse, Midjourney v9, and all 26 image models<br/>available in Adobe Firefly Boards", "subtitle"),
          Spacer(1, 14*mm),
          P("614 images placed. 570 of 572 Firefly cells generated.<br/>Two cells filtered. 2,090 metered credits.", "subtitle"),
          Spacer(1, 22*mm),
          P("D the Designer<br/>December 2026", "subtitle"),
          NextPageTemplate("portrait"), PageBreak()]

# ---------- Executive summary ----------
story += [P("Executive summary", "h1"),
 P("Retro Futura is a style system of 22 named variants defined in the Retro Futura Style Book v2. This test ran every variant through three generation surfaces: Muse, Midjourney v9 in relax mode, and every one of the 26 image models selectable in Adobe Firefly Boards at inventory time. The subject was held constant so the model and the variant definition were the variables."),
 P("The Muse set completed 22 of 22. The Midjourney set completed 22 of 22 as 2x2 grids. The Firefly matrix placed 570 of 572 cells. Two cells were filtered by the models themselves, Kling Image 4.0 on SBH and FLUX1.1 [pro] Ultra Raw on SB1, both with the message \"Generated output doesn't meet User Guidelines. Please try again.\" The prompts were not rewritten and the cells were not retried. Total metered cost was 2,090 credits as displayed: Gemini Nano Banana 3 at 1,210, Retro Noir Pop (beta) at 440, and Surreal Sci-Fi Exploration (beta) at 440. The other 23 models showed Unlimited access."),
 P("All results sit on one Firefly board in 28 numbered collections, 614 images in total, and all 570 placed Firefly images were extracted to local files and verified. The plates in this document are the labeled contact sheets, one per set, plus a 28 by 22 master index."),
 P("Three practical findings stand out. First, aspect ratio support varies enough that a fixed 3:2 frame could not be held across the roster; the closest landscape fallback was used and logged per model. Second, the live settings menus disagreed with the inventory pass for the FLUX models, so inventory data should not be trusted for production planning without a live check. Third, Firefly Boards extraction has a fault: the RF1 cell in 13 collections holds a cropped rendition on the board itself, and no download route recovers the full frame."),
]

# ---------- Method ----------
story += [P("Method", "h1"),
 P("Scope", "h2"),
 P("The test covers the 22 main Retro Futura variants only. Two sibling systems, Retro Futura: Industrial Space (6 codes) and Retro Futura: The Poster Department (10 codes), were excluded by ruling on 2026-12-11 so the run would feed a single labeled document. Son of Retro Futura converted as an empty shell with no instructions, so there was nothing to test. CNR appears twice in the style book and was counted once, giving 22 unique variants."),
 P("Controlled subject", "h2"),
 P("Non-bar variants used one subject: a lone adult spacer engineer standing before a vast machine formation on an alien plain, a small landed ship behind her. The six Space Bar variants define their own scene, a spacer engineer patron in a worn space station bar, 1970s retrofuturistic sci-fi, used future, vibrant neon lights, worn atmosphere. TTRPG-70F adapted the subject to a lone adult adventurer engineer before a monumental machine structure, small ship behind her. Variant codes were not included in prompt text."),
 P("Prompt construction", "h2"),
 P("Each prompt is the subject clause plus the variant clause drawn from the style book definition. Firefly form joins them as two sentences with no parameters. Midjourney form joins them with commas and appends --v 9 --ar 3:2 --relax. Muse received the same subject and definition. The full prompt list is in Appendix A."),
 P("Execution rules", "h2"),
 P("One generation per variant per model. Where a model returned multiple images per click, the first result was placed and the rest stayed in generation history. The prompt box was cleared and verified between variants. A filtered or failed variant was recorded with its exact message, skipped without rewriting the prompt, and strict variant order was kept, which shifts later cells one position earlier in that collection. Aspect consistency beat resolution: 3:2 preferred, 2K only if 3:2 remained available, 1K accepted where 3:2 existed only at 1K, closest landscape fallback otherwise. Metered models had their displayed cost verified before the first generation."),
 P("Layout", "h2"),
 P("Each model is one numbered collection on the board, five images per row in strict variant order: RF1 RF2 RF3 RF4 RF1b, then RF2a SB SB1 SBH SBD, then SBD1 SBD2 NSN CNR CNR1, then CNR2 RFR RFCH SLB TTRPG-70, then TTRPG-70F TTRPG-70SF. Per-image text labels are not placed on the board because collections do not accept text as a grid cell. Labels are carried by the contact sheets and this document."),
 P("Timeline", "h2"),
 P("Muse set generated 2026-12-11. Midjourney run 2026-12-11 23:46 to 2026-12-12 00:18 PT. Firefly inventory 2026-12-11 23:47 to 23:57 PT. Firefly batches ran 2026-12-12 00:42 to 2026-12-13 13:52 PT. Muse and Midjourney sets were placed on the board 2026-12-13. Extraction and verification completed 2026-12-13 evening."),
]

# ---------- Variant definitions ----------
variants = [
 ("RF1","RetroFuturistic Surrealism","1970s sci-fi and French animation, cavernous terrains and machine formations, figures merging into mechanical constructs, stark contrasts, soft inks and watercolors, synthetic cubism, onion skinning, rotoscope."),
 ("RF2","Expanded RetroFuturistic Surrealism","1970s sci-fi, French animation, 1980s sci-fi movie poster, surreal human forms blending with mechanical and architectural elements, pastels enriched with egg tempera, determined female engineer, Art Nouveau elegance."),
 ("RF3","RetroFuturistic Surrealism 3","Human and mechanical elements, stark graphic quality, pastels enriched with egg tempera, strong dark ink lines, white ink spatters, dreamlike, rugged terrain."),
 ("RF4","New Style Incorporating Japanese Elements","1970s sci-fi, French animation, Japanese anime, human forms connected to alien environment, pastels with egg tempera, Art Nouveau elegance, psychedelic industrial biomechanical elements, exotic life forms."),
 ("RF1b","Organic/machine integration","Organic and machine integration without specific gendered themes, 1970s retrofuturistic surrealism, soft inks and watercolors."),
 ("RF2a","Japanese animation influences","Japanese animation influences, surrealistic animated qualities, soft pastel colors, flowing inks, 1970s retrofuturistic surrealism."),
 ("SB","Space Bar (base)","Space bar on a space station, vibrant neon lights, worn used-future atmosphere, 1970s retrofuturistic sci-fi film."),
 ("SB1","Space Bar, collage","Torn edges, rough paper texture, dark theme, collage elements, bold ink outlines, dynamic white ink spatters."),
 ("SBH","Space Bar Human","Multi-ethnic human characters in a space bar."),
 ("SBD","Space Bar Diverse","Mixture of aliens and robots in the space bar."),
 ("SBD1","Space Bar dark vintage","Dark vintage space bar, torn paper texture, humans, aliens and mythic creatures."),
 ("SBD2","Space Bar embrace","Humans and worn robots, a human and a robot embracing in the bar."),
 ("NSN","Neo-Space Nouveau","1970s retrofuturistic sci-fi with Art Nouveau, French animation and 1970s Japanese anime, flowing lines, ornate details, pastels with egg tempera, used future, symbiosis of life and environment."),
 ("CNR","Cosmic Neon Retro","Neon greens, deep blues, vivid pinks and purples, swirling patterns, dynamic lines, distressed paper, ink spatters, torn textures, glowing accents, cosmic horror atmosphere."),
 ("CNR1","Cosmic Neon Retro-1","Neon palette with subtle reds, yellows, dark greys and blacks, bold blocky minimal typography, textured background, tension, isolation, gritty."),
 ("CNR2","Cosmic Neon Retro-2","Bright neon, swirling dynamic glowing composition, ripped paper, white ink, chalk, scribbles, crumples, halftone, stencils, slightly eerie cosmic horror."),
 ("RFR","Retrofuture Realism","1970s retrofuture sci-fi, blue-collar corporate life, space exploration, realistic designs."),
 ("RFCH","Retrofuture Cosmic Horror","1970s retrofuture with cosmic horror, vivid colors, otherworldly terror."),
 ("SLB","Surreal Lowbrow","1970s retrofuture, blue-collar sci-fi, paranoia fiction, corporate life, surreal elements."),
 ("TTRPG-70","Tabletop manual, base","1970s and 80s tabletop role-playing game manual illustration style, ink and halftone."),
 ("TTRPG-70F","Tabletop manual, fantasy","1970s-80s tabletop RPG fantasy manual illustration, magic and adventure imagery."),
 ("TTRPG-70SF","Tabletop manual, sci-fi","1970s retrofuture science fiction tabletop RPG manual illustration, blue-collar corporate space exploration, ink and halftone."),
]
story += [P("Variant definitions", "h1"),
 P("Definitions are from Retro Futura Style Book v2 Public.pdf. The local retro-futura skill file is a provenance stub with no variant definitions, so the style book is the source of truth for this test. The clause column is the text carried into the prompts."),
 table(["Code","Name","Variant clause"], variants, [22*mm, 42*mm, CW-64*mm])]

# ---------- Model roster ----------
models = [
 ("01","Firefly Image 5","Landscape 9:7, 2K","22/22","Unlimited"),
 ("02","Kling Image 4.0","Wide 3:2, 2K","21/22, SBH filtered","Unlimited"),
 ("03","Flux 3 Image","Wide 3:2, 2K","22/22","Unlimited"),
 ("04","Gemini Nano Banana 3","Wide 3:2, 1K, Thinking Medium","22/22","55 each, 1,210"),
 ("05","Gemini Nano Banana 2.1","Wide 3:2, 2K","22/22","Unlimited"),
 ("06","GPT Image 2.6 Flare","Landscape 3:2, 1K, Quality Medium","22/22","Unlimited"),
 ("07","GPT Image 2.6 Sunburst","Landscape 3:2, 1K, Quality Medium","22/22","Unlimited"),
 ("08","GPT Image 2.5 Sunburst","Landscape 3:2, 1K, Quality Medium","22/22","Unlimited"),
 ("09","GPT Image 2.5 Flare","Landscape 3:2, 1K, Quality Medium","22/22","Unlimited"),
 ("10","HUMAIN Image 1","Landscape 9:7, no resolution control","22/22","Unlimited"),
 ("11","Runway Gen-4 Image","Landscape 4:3, no resolution control","22/22","Unlimited"),
 ("12","Firefly Image 4 Ultra","Landscape 9:7, Content type Auto","22/22","Unlimited"),
 ("13","Firefly Image 4","Landscape 9:7, Content type Auto, 4 per click","22/22","Unlimited"),
 ("14","Firefly Image 3","Landscape 9:7, Content type Auto, 4 per click","22/22","Unlimited"),
 ("15","Firefly Image 3 (Fast)","Landscape 9:7, Content type Auto, 4 per click","22/22","Unlimited"),
 ("16","FLUX.2 [pro]","Landscape 45:34","22/22","Unlimited"),
 ("17","FLUX.1 Kontext [max]","Landscape 74:55","22/22","Unlimited"),
 ("18","FLUX.1 Kontext [pro]","Landscape 74:55","22/22","Unlimited"),
 ("19","FLUX1.1 [pro]","Landscape 45:34","22/22","Unlimited"),
 ("20","FLUX1.1 [pro] Ultra","Landscape 37:28","22/22","Unlimited"),
 ("21","FLUX1.1 [pro] Ultra Raw","Landscape 37:28","21/22, SB1 filtered","Unlimited"),
 ("22","Gemini 3.1 (w/ Nano Banana 2)","Wide 3:2, 2K, Google Search off","22/22","Unlimited"),
 ("23","Gemini 3 (w/ Nano Banana Pro)","Wide 3:2, 2K, Google Search off","22/22","Unlimited"),
 ("24","GPT Image 2","Landscape 3:2, Quality Medium","22/22","Unlimited"),
 ("25","Retro Noir Pop (beta)","Landscape 9:7, Content type Auto, 2 per click","22/22","20 each, 440"),
 ("26","Surreal Sci-Fi Exploration (beta)","Landscape 9:7, Content type Auto, 2 per click","22/22","20 each, 440"),
 ("27","Muse","Uploaded set, WebP","22/22","n/a"),
 ("28","Midjourney v9","--v 9 --ar 3:2 --relax, 2x2 grids 2688x1792","22/22","Relax mode"),
]
story += [P("Model roster and settings", "h1"),
 P("The roster is the live Firefly Boards inventory of 2026-12-11: 11 models in the main picker, 13 under More models, 2 Custom Models, in picker order. Muse and Midjourney sit on the same board as collections 27 and 28. Settings below are what was actually used, not what the inventory predicted."),
 table(["No.","Model","Settings used","Placed","Credits"], models,
       [12*mm, 52*mm, CW-12*mm-52*mm-34*mm-30*mm, 34*mm, 30*mm]),
 P("Aspect ratio findings", "h2"),
 P("True 3:2 was achieved on Kling Image 4.0, Flux 3 Image, Gemini Nano Banana 3, Gemini Nano Banana 2.1, Gemini 3.1, Gemini 3, and GPT Image 2, and on the four GPT Image 2.5 and 2.6 models at 1K only, because 2K on those models forces 16:9. Fallbacks: 9:7 on Firefly Image 5, Firefly Image 4 Ultra, Firefly Image 4, Firefly Image 3, Firefly Image 3 (Fast), HUMAIN Image 1, and both custom models; 4:3 on Runway Gen-4 Image; 45:34 on FLUX.2 [pro] and FLUX1.1 [pro]; 74:55 on both Kontext models; 37:28 on FLUX1.1 [pro] Ultra and Ultra Raw."),
 P("The inventory pass was wrong about FLUX aspect support. It recorded 3:2 as available on FLUX.2 [pro]; the live menu offered no 3:2, and 45:34 was used. It recorded 45:34 for the Kontext models; the live landscape option was 74:55. Any production plan that depends on a specific frame should verify the live menu on the day, not the inventory."),
 P("Resolution was not held constant. Nano Banana 3 ran at 1K by ruling after the panel showed 80 credits at 2K against 55 at 1K. The GPT Image 2.5 and 2.6 models ran at 1K to keep 3:2. Firefly Image 3 (Fast) extracted at 577x449. Cross-model sharpness comparisons should account for this."),
]

# ---------- Results by family ----------
story += [P("Results by variant family", "h1"),
 P("Findings below come from the batch logs and visual checks recorded during the run. Where the logs do not support a claim about a specific model, no claim is made. The plates are the evidence; this section records what was noted at the time."),
 P("RF core: RF1, RF2, RF3, RF4, RF1b, RF2a", "h2"),
 P("In the Muse set these separated cleanly: RF1 the loosest and most watercolor-like, RF2 a full poster treatment, RF3 the grittiest with ink spatter, RF4 the most delicate Japanese pastel, RF2a soft anime watercolor. RF1b drifted near photoreal despite its illustrated definition. In Midjourney the engineer shrinks to a small survey figure and the machine landscape dominates, so RF1 through RF2a separate far less than in Muse. On FLUX.2 [pro], RF1 and RF2 rendered near-identically on the shared default seed; both were verified against their loaded prompts, so the similarity is a model behavior, not a prompt error."),
 P("Space Bar: SB, SB1, SBH, SBD, SBD1, SBD2", "h2"),
 P("The Space Bar family is the most drift-prone toward photorealism. In Muse, SB, SBH, SBD, and SBD2 rendered near photoreal, while SB1 and SBD1, which specify torn paper and collage, held the illustrated register; SBD1 was the most graphic of the batch, with torn collage border, a goat-headed patron, and a small dragon on the bar. The engineer rendered male in Muse SB, SB1, and SBD despite the subject specifying her. In Midjourney the Space Bar family is the strongest area of the set, neon and atmosphere carrying the scene. Both filtered cells in the whole matrix are Space Bar variants: Kling SBH and Ultra Raw SB1. Flux 3 generated SBH from the same prompt Kling filtered, so the filter is a model gatekeeper difference, not a prompt problem."),
 P("NSN: Neo-Space Nouveau", "h2"),
 P("NSN separated cleanly in Muse: pastel egg tempera, ornate Art Nouveau border, flowing organic machine architecture, subject and ship readable. It is one of the variants whose definition carries enough specific surface instruction, flowing lines, ornate detail, symbiosis of life and environment, to hold its register without collage or ink cues."),
 P("CNR family: CNR, CNR1, CNR2", "h2"),
 P("The CNR trio is the closest family in the set. In Muse they separate mainly by texture and darkness: CNR the cleanest neon, CNR1 the darkest and grittiest with blocky lettering, CNR2 the most collage-damaged, and portrait format in that render. In Midjourney the CNR family goes almost fully abstract. Anyone using the trio as three distinct looks should expect the distinction to be fragile and model-dependent."),
 P("RFR, RFCH, SLB", "h2"),
 P("RFR photorealism is by definition and rendered that way in Muse: blue-collar engineer, hard hat, corporate patches, weathered plant. RFCH held vivid purple and teal cosmic horror with tentacled machine towers. SLB held its paranoia register with surveillance node and signage over a rusted machine sprawl. On GPT Image 2, RFR took about five and a half minutes to generate and completed without retry, the slowest single cell noted in the logs."),
 P("TTRPG family: TTRPG-70, TTRPG-70F, TTRPG-70SF", "h2"),
 P("The three TTRPG variants separated cleanly in Muse as ink and halftone manual pages, with bordered text and caption strips. In Midjourney they drop color into black and white manual register, unlike the Muse renders. The ink and halftone instruction is the strongest register lock in the system: it survives across surfaces where pastel and watercolor instructions drift."),
]

# ---------- Model notes ----------
story += [P("Model notes", "h1"),
 P("Muse. 22 of 22, no generation failures, each image visually checked. Clean separations on RF2, RF3, RF4, RF2a, NSN, SBD1, and the TTRPG trio. Photoreal drift on RF1b, SB, SBH, SBD, SBD2. Two portrait sources, RF2 and CNR2, sit as narrower cells on the board."),
 P("Midjourney v9, relax mode. 22 of 22 grids at 2688x1792, submitted once each, no failures or rejections. Relax mode was verified in Settings before any submission. The grid is the record; no quadrant was singled out as the representative. Eight grid files later went missing from local disk and were re-downloaded from their original job pages at full size, no regeneration. The RF1 cell displays as a zoomed center crop on the Firefly board despite delete and re-upload attempts; the local file is correct and the plate in this document shows it properly."),
 P("Firefly Image 5. 22 of 22 at 9:7, 2K. One extra invalid generation ran when the prompt box merged RF1 and RF2 text; it was not placed, and the clear-and-verify rule for the prompt box dates from this batch."),
 P("Kling Image 4.0. 21 of 22. SBH filtered. True 3:2 at 2K."),
 P("Flux 3 Image. 22 of 22 including SBH, the prompt Kling filtered."),
 P("Gemini Nano Banana 3. The only heavily metered model: 55 credits per image at 1K, 1,210 total, after a ruling to drop from 2K at 80 credits. Thinking Medium, search and transparent toggles off."),
 P("GPT Image 2.5 and 2.6, Flare and Sunburst. All four share the same constraint: 3:2 only at 1K, 2K forces 16:9. All ran 3:2 at 1K, Quality Medium, unlimited."),
 P("HUMAIN Image 1 and Runway Gen-4 Image. Neither offers 3:2. HUMAIN ran 9:7, Runway 4:3, neither with a resolution control. The extracted HUMAIN sheet shows Saudi dress, consistent with the model."),
 P("Firefly Image 4, Image 3, and Image 3 (Fast). Each returns four images per Generate click. The first was placed; 66 extras per model remain in generation history. Batch 13, Firefly Image 4, hit a rate limit at RF2 with the message \"For security reasons, we limit too many generations in a short amount of time. Please try again later.\" It cleared after a 120-second wait, and 60-second pacing before each submission avoided repeats in Batches 13, 14, and 15."),
 P("FLUX family. Aspect support is the story: 45:34, 74:55, and 37:28 fallbacks, none offering 3:2 live. Ultra Raw filtered SB1, the second filtered cell of the matrix. FLUX.2 [pro] rendered RF1 and RF2 near-identically on the shared default seed."),
 P("Gemini 3.1 and Gemini 3. Both true 3:2 at 2K, unlimited, Google Search off. Batch 22 survived two canvas blanks and a tab crash with board and history verified intact. Batch 23's final placement was interrupted by a browser failure and completed from history without regeneration."),
 P("Custom models. Retro Noir Pop (beta) and Surreal Sci-Fi Exploration (beta) each return two images per click; the first was placed, 22 extras per model in history. Displayed cost verified at exactly 20 credits before the first generation of each batch, 440 per model. The extracted sheets support the assignment: orange and red noir against teal surreal."),
]

# ---------- Failures and limitations ----------
story += [P("Failures and limitations", "h1"),
 P("Filtered cells. Two of 572: Kling Image 4.0 SBH and FLUX1.1 [pro] Ultra Raw SB1, both \"Generated output doesn't meet User Guidelines. Please try again.\" Skipped without prompt rewrites, by design. The matrix is therefore 570 placed cells, and those two collections hold 21 images with later variants shifted one cell earlier in grid order. The contact sheets mark the missing cells FILTERED."),
 P("Rate limit. One incident, Batch 13 at RF2, cleared with a wait and pacing. No other rate limits across 26 batches."),
 P("Invalid generation. One, in Batch 1, from merged prompt text. Not placed. No other invalid generations were logged."),
 P("Frame and resolution inconsistency. Aspect ratios range from 3:2 to 37:28 and resolutions from 577x449 to 2531x1699. This is a property of the roster, recorded per model, and it limits fine-grained cross-model comparison of composition and sharpness."),
 P("Seed behavior. FLUX.2 [pro] RF1 and RF2 are near-identical on the shared default seed. Seeds were left at defaults throughout, so seed sensitivity was not tested."),
 P("Single sample. One generation per cell, first result placed where models returned several. Nothing here measures variance within a model, and the extras in generation history were not evaluated."),
 P("Subject drift. The controlled subject did not hold everywhere: the engineer rendered male in three Muse Space Bar variants, and Midjourney reduces her to a small figure across the RF core. Gender and scale fidelity vary by model and variant family."),
]

# ---------- Extraction and verification ----------
story += [P("Extraction and verification", "h1"),
 P("Board. Retro Futura, Model Test (Muse, Midjourney, Firefly Boards), https://firefly.adobe.com/boards/id/urn:aaid:sc:US:9f1f86ae-9cb4-48ae-b678-e27663c8caa5. 28 collections, 614 images: 570 Firefly, 22 Muse, 22 Midjourney."),
 P("Extraction route. Firefly Boards offers no whole-board export. Per-collection download produces a ZIP of individual images numbered in grid order, verified against variant order on collection 01 before proceeding: bar scenes at positions 7 to 12, NSN at 13, neon CNR family at 14 to 16, ink TTRPG at 20 to 22. Kling's bulk export failed repeatedly with \"Can't export 1 PNG. Please try again.\" and was extracted per-image. Four collections, 05, 06, 07, and 16, did not land on the first pass and were re-pulled. Final state: 570 of 570 placed Firefly images on local disk, organized by collection and renamed by variant, plus Muse 22 of 22 and Midjourney 22 of 22."),
 P("Formats. JPG collections: 04, 12, 13, 14, 15, 16, 19, 20, 21, 25, 26. All other Firefly collections PNG. Muse and Midjourney WebP."),
 P("RF1 crop fault. In 13 collections the RF1 cell holds a cropped, zoomed rendition on the board itself: 10, 11, 12, 13, 15, 17, 18, 19, 20, 21, 22, 23, 24. Per-image re-download returns the same crop at the same dimensions, visually confirmed, so the full frame cannot be recovered by download. Full-frame RF1 exists in collections 01, 02, 03, 04, 05, 06, 07, 08, 09, 14, 16, 25, 26. The plates show the crop where it exists; it is labeled in the extraction log."),
 P("Mapping uncertainty. Arrival order is the only evidence distinguishing same-aspect, same-size-class pairs in the extracted ZIPs: 08 against 09, 12 against 13 against 14, 17 against 18, 22 against 23, and 25 against 26, though sheet content supports the 25 and 26 assignment. Variant order within every sheet was visually verified, bars in SB slots, neon in CNR slots, ink and manual register in TTRPG slots, on all 28 sheets and the master index. The uncertainty is about which sibling model a sheet belongs to, not about variant order."),
 P("Verification. Every contact sheet was visually inspected. Counts were checked per collection: 22 of 22 except Kling 21 of 21 and Ultra Raw 21 of 21, the two filtered cells accounting for the difference."),
]

# ---------- Plates ----------
story += [PageBreak(), P("Contact sheet plates", "h1"),
 P("One plate per set, 28 sets in board order, five per row in strict variant order with variant labels. Filtered cells are marked FILTERED. RF1 appears as the board crop in the 13 collections listed in the extraction section. The master index follows the plates.")]

plate_names = {
 "01":"01 Firefly Image 5","02":"02 Kling Image 4.0","03":"03 Flux 3 Image",
 "04":"04 Gemini Nano Banana 3","05":"05 Gemini Nano Banana 2.1","06":"06 GPT Image 2.6 Flare",
 "07":"07 GPT Image 2.6 Sunburst","08":"08 GPT Image 2.5 Sunburst","09":"09 GPT Image 2.5 Flare",
 "10":"10 HUMAIN Image 1","11":"11 Runway Gen-4 Image","12":"12 Firefly Image 4 Ultra",
 "13":"13 Firefly Image 4","14":"14 Firefly Image 3","15":"15 Firefly Image 3 (Fast)",
 "16":"16 FLUX.2 [pro]","17":"17 FLUX.1 Kontext [max]","18":"18 FLUX.1 Kontext [pro]",
 "19":"19 FLUX1.1 [pro]","20":"20 FLUX1.1 [pro] Ultra","21":"21 FLUX1.1 [pro] Ultra Raw",
 "22":"22 Gemini 3.1 (w/ Nano Banana 2)","23":"23 Gemini 3 (w/ Nano Banana Pro)",
 "24":"24 GPT Image 2","25":"25 Retro Noir Pop (beta)","26":"26 Surreal Sci-Fi Exploration (beta)",
 "27":"27 Muse","28":"28 Midjourney v9",
}
sheet_files = sorted(glob.glob(os.path.join(SHEETS, "[0-9][0-9]-*.jpg")))
sheet_files = [f for f in sheet_files if not os.path.basename(f).startswith("00-")]
for f in sheet_files:
    num = os.path.basename(f)[:2]
    story += [KeepTogether([P(f"Plate {plate_names.get(num, num)}", "plate"),
                            Image(f, width=CW, height=CW*1720/1900)]),
              PageBreak()]

# master index, landscape
master = os.path.join(SHEETS, "00-master-index-28x22.jpg")
story += [NextPageTemplate("landscape"), PageBreak(),
          P("Master index: 28 sets by 22 variants", "plate"),
          P("Rows are sets in board order, 01 to 28. Columns are variants in strict order. Filtered cells and RF1 crops appear as they do on the plates.", "small"),
          Image(master, width=(lh-52*mm)*4700/4260, height=lh-52*mm),
          NextPageTemplate("portrait"), PageBreak()]

# ---------- Appendix A: exact prompts ----------
story += [P("Appendix A: exact prompts", "h1"),
 P("Firefly form is given in full. Midjourney form is the same subject and clause joined with commas, lowercase subject start, ending --v 9 --ar 3:2 --relax. Muse received the same subject and definition. Variant codes were not in the prompt text."),
]
nonbar = "A lone adult spacer engineer standing before a vast machine formation on an alien plain, a small landed ship behind her."
bar = "A spacer engineer patron in a worn space station bar, 1970s retrofuturistic sci-fi, used future, vibrant neon lights, worn atmosphere."
for code, name, clause in variants:
    if code.startswith("SB"):
        subj = bar
    elif code == "TTRPG-70F":
        subj = "A lone adult adventurer engineer standing before a monumental machine structure on a plain, a small ship behind her."
    else:
        subj = nonbar
    clause_txt = clause.rstrip(".")
    clause_txt = clause_txt[0].upper() + clause_txt[1:]
    story += [P(f"{code}, {esc(name)}", "h2"),
              P(esc(f"{subj} {clause_txt}."), "prompt")]

# ---------- Appendix B: file inventory ----------
story += [P("Appendix B: file inventory summary", "h1"),
 P("Working folder: skill-tests/retro-futura-family-model-test. Logs: PLAN.md, PROMPTS.md, FIREFLY-BOARDS-MODELS.md, FIREFLY-BATCHES.md, MIDJOURNEY-LOG.md with all 22 Midjourney job URLs. Muse set and logs: skill-tests/retro-futura-variants, 22 WebP files, README.md, log-batch-a.md through log-batch-e.md, labeled contact sheet. Midjourney grids: midjourney/CODE-grid.webp, 22 files at 2688x1792, plus contact-sheet-midjourney-22.jpg. Firefly extraction: firefly-extract/, one folder per collection with files renamed NN-VARIANT.ext, EXTRACTION-LOG.md, rf1-repull-check.jpg, and contact-sheets-final/ with 28 labeled sheets plus 00-master-index-28x22.jpg at 4700x4260. Upload copies for board placement: upload-muse/ and upload-mj/, 22 files each in variant order."),
 P("Counts. Firefly placed 570, extracted 570. Muse 22. Midjourney 22 grids. Board total 614 images in 28 collections. Metered credits 2,090 as displayed. Filtered cells 2. RF1 board crops 13 collections. JPG collections 11, PNG collections 15, WebP sets 2."),
 P("Source gaps. The local retro-futura skill file carries no variant definitions; definitions came from the style book PDF. Per-image generation timestamps and seeds were not logged beyond batch completion times and default-seed notes. The model-returned extras in Firefly history, 66 each for Firefly Image 4, Image 3, and Image 3 (Fast), and 22 each for the two custom models, were not extracted or evaluated. Same-aspect sibling mapping rests on arrival order as stated in the extraction section."),
]

doc.build(story)
print("built", OUT, os.path.getsize(OUT))
