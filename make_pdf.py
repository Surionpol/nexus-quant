# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                               TableStyle, HRFlowable)
from reportlab.lib.enums import TA_LEFT

DARK = colors.HexColor("#16213e")
BLUE = colors.HexColor("#0f3460")
RED  = colors.HexColor("#e94560")
GOLD = colors.HexColor("#caa200")
LGREY= colors.HexColor("#f5f6fa")

styles = getSampleStyleSheet()
def st(name, **kw):
    kw.setdefault("fontName", "Helvetica")
    kw.setdefault("fontSize", 10)
    kw.setdefault("leading", 14)
    return ParagraphStyle(name, parent=styles["Normal"], **kw)

h1   = st("h1", fontName="Helvetica-Bold", fontSize=19, textColor=DARK, leading=22, spaceAfter=2)
sub  = st("sub", fontSize=9, textColor=colors.HexColor("#555555"), spaceAfter=8)
h2   = st("h2", fontName="Helvetica-Bold", fontSize=13, textColor=BLUE, spaceBefore=14, spaceAfter=4)
h3   = st("h3", fontName="Helvetica-Bold", fontSize=10.5, textColor=BLUE, spaceBefore=8, spaceAfter=2)
body = st("body", fontSize=9.5, leading=13, spaceAfter=4)
cell = st("cell", fontSize=8.5, leading=11)
cellb= st("cellb", fontName="Helvetica-Bold", fontSize=8.5, leading=11)
cellw= st("cellw", fontName="Helvetica-Bold", fontSize=8.5, leading=11, textColor=colors.white)
winbig = st("winbig", fontName="Helvetica-Bold", fontSize=13, textColor=colors.white, leading=17)
winsm  = st("winsm", fontSize=10, textColor=colors.white, leading=14)
alert  = st("alert", fontSize=9, leading=12)

E = []
def P(t, s=body): E.append(Paragraph(t, s))

P("Gaming Laptop Karsilastirma &amp; Karar Raporu", h1)
P("Iki teknoloji uzmani agent tarafindan hazirlandi &middot; 21 Haziran 2026", sub)

# Machines table
data = [[Paragraph("Makine", cellw), Paragraph("CPU", cellw), Paragraph("GPU", cellw), Paragraph("RAM", cellw)],
        [Paragraph("A - HyperX OMEN 15 (2026)", cellb), Paragraph("Intel Core i5-14450HX", cell), Paragraph("RTX 5060 Laptop", cell), Paragraph("24 GB", cell)],
        [Paragraph("B - ASUS TUF Gaming F16 (2025)", cellb), Paragraph("Intel Core i7-14650HX", cell), Paragraph("RTX 5060 Laptop", cell), Paragraph("16 GB", cell)]]
t = Table(data, colWidths=[5.6*cm, 4.2*cm, 3.6*cm, 3.0*cm])
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),DARK),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#cccccc")),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LGREY]),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),("LEFTPADDING",(0,0),(-1,-1),6)]))
E.append(Spacer(1,8)); E.append(t); E.append(Spacer(1,10))

# Winner box
win = Table([[Paragraph("GENEL KAZANAN: ASUS TUF Gaming F16 (Makine B)", winbig)],
             [Paragraph("Agirlikli puan:  TUF 8.06   /   OMEN 7.28", winsm)]], colWidths=[16.4*cm])
win.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),BLUE),("TOPPADDING",(0,0),(-1,-1),8),
    ("BOTTOMPADDING",(0,0),(-1,-1),8),("LEFTPADDING",(0,0),(-1,-1),14),("TEXTCOLOR",(0,0),(-1,-1),colors.white)]))
E.append(win); E.append(Spacer(1,8))

# Critical finding box
crit = Table([[Paragraph("<b>En kritik bulgu - \"RTX 5060\" esit degil:</b> Her iki makinede de ayni GPU var ama TUF onu tam "
    "<b>115W TGP</b>'de, OMEN ise ince sasisi yuzunden <b>~80W</b> civarinda calistiriyor. Bu, oyunlarda "
    "<b>%15-30 / +20 FPS'e</b> varan gercek fark demek - gaming laptop'in asil isinde TUF lehine en guclu arguman.", alert)]],
    colWidths=[16.4*cm])
crit.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#fde8ec")),("LINEBEFORE",(0,0),(0,-1),3,RED),
    ("TOPPADDING",(0,0),(-1,-1),7),("BOTTOMPADDING",(0,0),(-1,-1),7),("LEFTPADDING",(0,0),(-1,-1),10),("RIGHTPADDING",(0,0),(-1,-1),8)]))
E.append(crit)

# Section 1
P("1. Teknik Karsilastirma Ozeti", h2)
rows = [["Kategori","OMEN 15 (A)","TUF F16 (B)"],
 ["CPU","i5-14450HX - 10C/16T","i7-14650HX - 16C/24T - <b>+%28-45 cok cekirdek</b>"],
 ["GPU (TGP)","RTX 5060 - ~80W","RTX 5060 - <b>tam 115W</b>"],
 ["RAM","24 GB (32GB'a kadar)","16 GB (64GB'a kadar, ucuz yukseltme)"],
 ["Ekran","<b>2.8K OLED 240Hz 1100 nit</b> (ust SKU)","16\" IPS 165Hz, ~298 nit (soluk)"],
 ["Termal/Akustik","<b>Cok dengeli</b> - CPU &lt;=85C - sessiz","CPU ~95C throttling - gurultulu"],
 ["Depolama","<b>1TB PCIe Gen5</b> standart","baz 512GB Gen4 - 2x M.2 yuva"],
 ["Portlar","USB-C, 2x USB-A, HDMI 2.1","<b>Thunderbolt 4</b> + USB-C, Wi-Fi 6E"],
 ["Pil","70/83Wh - 330W hizli sarj","90Wh - oyunda ~1 saat"],
 ["Fiyat (~)","~$1.340 (OLED daha pahali)","~$1.499 (i7/32GB/1TB dogru SKU)"]]
td = [[Paragraph(c, cellw if i==0 else (cellb if j==0 else cell)) for j,c in enumerate(r)] for i,r in enumerate(rows)]
t1 = Table(td, colWidths=[3.2*cm, 6.4*cm, 6.8*cm])
t1.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),DARK),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#cccccc")),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LGREY]),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4),("LEFTPADDING",(0,0),(-1,-1),5)]))
E.append(t1)

# Section 2 scoring
P("2. Agirlikli Puanlama (10 uzerinden)", h2)
srows = [["Kategori","Agirlik","OMEN 15 (A)","TUF F16 (B)"],
 ["Oyun performansi (GPU/TGP)","25%","7.0","9.0"],
 ["CPU / uretkenlik","18%","6.5","9.0"],
 ["Ekran","12%","8.5*","7.0"],
 ["RAM (kapasite + yukseltme)","8%","7.5","8.0"],
 ["Termal / akustik","12%","9.0","6.0"],
 ["Genisletilebilirlik","10%","6.0","9.0"],
 ["Fiyat / deger","15%","7.5","7.5"],
 ["AGIRLIKLI TOPLAM","100%","7.28","8.06"]]
std = [[Paragraph(c, cellw if i==0 else cellb) for c in r] for i,r in enumerate(srows)]
t2 = Table(std, colWidths=[7.0*cm, 2.4*cm, 3.5*cm, 3.5*cm])
t2.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),DARK),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#cccccc")),
    ("ROWBACKGROUNDS",(0,1),(-1,-2),[colors.white,LGREY]),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ("BACKGROUND",(0,-1),(-1,-1),DARK),("TEXTCOLOR",(0,-1),(-1,-1),colors.white),
    ("ALIGN",(1,0),(-1,-1),"CENTER"),
    ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4),("LEFTPADDING",(0,0),(-1,-1),5)]))
E.append(t2)
P("* OMEN ekran puani ust OLED SKU varsayimiyla; baz panelle ~7.0'a duser ve fark TUF lehine acilir.", sub)

# Section 3 profiles
P("3. Kullanici Profiline Gore Oneri", h2)
prows = [["Profil","Daha uygun","Neden"],
 ["Saf oyuncu (FPS onceligi)","TUF F16","115W TGP = daha yuksek ham FPS, 165Hz yeterli"],
 ["Icerik ureticisi / yayinci","TUF F16","i7'nin +%28-45 cok cekirdek gucu, Thunderbolt 4"],
 ["Ogrenci / genel kullanim","OMEN 15","Sessiz, serin, 1TB+24GB hazir, dengeli"],
 ["Tasinabilirlik onceligi","OMEN 15","Kompakt 15.3\", hizli sarj, iyi termal/akustik"]]
ptd = [[Paragraph(c, cellw if i==0 else (cellb if j<2 else cell)) for j,c in enumerate(r)] for i,r in enumerate(prows)]
t3 = Table(ptd, colWidths=[4.4*cm, 2.8*cm, 9.2*cm])
t3.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),DARK),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#cccccc")),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LGREY]),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4),("LEFTPADDING",(0,0),(-1,-1),5)]))
E.append(t3)

# Section 4 decision
P("4. Net Karar", h2)
P("<b>TUF Gaming F16 (B)</b> performans ve uretkenlik onceligindeki alicilarin cogunlugu icin net kazanan:", body)
P("&bull; <b>GPU esit degil:</b> 115W tam guc -&gt; oyunlarda %15-30 / +20 FPS avantaj", body)
P("&bull; <b>CPU ustunlugu:</b> i7-14650HX cok cekirdekte +%28-45", body)
P("&bull; <b>Genisletilebilirlik:</b> Thunderbolt 4, 2x M.2, 64GB RAM, Wi-Fi 6E", body)
P("&bull; <b>Bedeli:</b> daha sicak/gurultulu, ~1 saat oyun pili, soluk ekran, baz 512GB", body)

P("OMEN 15 hangi durumda dogru tercih?", h3)
P("&bull; Sessizlik + serinlik + tasinabilirlik onceligiyse", body)
P("&bull; Renk-kritik gorsel is yapip butce 2.8K OLED 240Hz 1100 nit panele yetiyorsa", body)
P("&bull; Kutudan 1TB Gen5 + 24GB hazir isteyen, FPS'in son %20'sini onemsemeyen kullanici", body)

# Section 5 warnings
P("5. Iki Kritik Satin Alma Uyarisi", h2)
def warnbox(txt):
    w = Table([[Paragraph(txt, alert)]], colWidths=[16.4*cm])
    w.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#fff3cd")),("LINEBEFORE",(0,0),(0,-1),3,colors.HexColor("#ffc107")),
        ("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6),("LEFTPADDING",(0,0),(-1,-1),10),("RIGHTPADDING",(0,0),(-1,-1),8)]))
    E.append(w); E.append(Spacer(1,5))
warnbox("<b>1. TUF alirken SKU dogrula:</b> Bircok i7-14650HX listesi aslinda <b>RTX 5050</b> iceriyor. Mutlaka "
        "<b>\"RTX 5060 8GB GDDR7\"</b> yazan modeli al (Best Buy ~$1.499 / i7+32GB+1TB).")
warnbox("<b>2. OMEN'de \"i5-14450HX + 24GB\" SKU'sunun gercekten var oldugunu</b> ve aldigin fiyat bandinin OLED paneli "
        "icerip icermedigini teyit et - yoksa ekran avantaji kagit ustunde kalir.")

E.append(Spacer(1,8))
E.append(HRFlowable(width="100%", thickness=0.6, color=colors.HexColor("#cccccc")))
P("Yontem: Coklu kaynak web arastirmasi + capraz dogrulama (Notebookcheck, Intel ARK, NVIDIA, Best Buy, HP/HyperX, "
  "Tom's Hardware). Belirsiz noktalar: OMEN 15 net RTX 5060 TGP degeri, i5+24GB SKU mevcudiyeti, guncel Turkiye TL "
  "fiyatlari. Satin almadan once uretici/bayiden teyit onerilir.",
  st("foot", fontSize=8, textColor=colors.HexColor("#777777"), leading=10, spaceBefore=4))

doc = SimpleDocTemplate("/home/user/nexus-quant/laptop_karsilastirma.pdf", pagesize=A4,
    leftMargin=1.6*cm, rightMargin=1.6*cm, topMargin=1.5*cm, bottomMargin=1.4*cm,
    title="Gaming Laptop Karsilastirma Raporu")
doc.build(E)
print("PDF created")
