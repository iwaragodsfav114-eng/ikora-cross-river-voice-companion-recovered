from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import textwrap
out=Path('/home/ubuntu/ikora-repo/video/frames'); out.mkdir(parents=True,exist_ok=True)
W,H=1280,720
BG='#15594C'; CREAM='#FFF9ED'; MINT='#B9D6C8'; DARK='#113E36'; SOFT='#E5EEE8'; GREY='#687076'
try:
    bold=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',42)
    regular=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26)
    small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
    tiny=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
except: bold=regular=small=tiny=ImageFont.load_default()
def base(kicker,title,sub):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((70,58),kicker,fill=MINT,font=tiny)
    d.text((70,92),title,fill=CREAM,font=bold)
    d.multiline_text((70,154),textwrap.fill(sub,55),fill='#D8E7DE',font=small,spacing=8)
    d.rounded_rectangle((790,40,1210,680),radius=35,fill='#0F493E',outline='#2D7566',width=2)
    return im,d
# 1 purpose
im,d=base('IKORA · CROSS RIVER','A voice companion for the next useful step.','Ikora reduces the friction between a person’s question and practical support — with voice-first prompts, reflection, and private notes.')
d.rounded_rectangle((835,120,1165,600),radius=28,fill=CREAM)
d.text((875,155),'What do you need',fill=DARK,font=bold); d.text((875,205),'today?',fill=DARK,font=bold)
d.rounded_rectangle((875,290,1125,390),radius=18,fill='#F1E8D7'); d.text((900,315),'What are you feeling?',fill=GREY,font=small)
d.ellipse((960,445,1080,565),fill=BG); d.text((1000,473),'◉',fill=CREAM,font=bold)
im.save(out/'01-purpose.png')
# 2 routine
im,d=base('FEATURE 01','Daily routine','A simple check-in helps people say what they need today and receive a conversational response.')
d.rounded_rectangle((835,120,1165,600),radius=28,fill=CREAM)
d.text((875,155),'DAILY ROUTINE',fill=BG,font=tiny); d.text((875,205),'How is your day',fill=DARK,font=bold); d.text((875,255),'going so far?',fill=DARK,font=bold)
d.rounded_rectangle((875,340,1125,430),radius=16,fill=SOFT); d.text((900,365),'I need help planning',fill=DARK,font=small)
d.rounded_rectangle((875,465,1030,520),radius=15,fill=BG); d.text((904,482),'Continue',fill=CREAM,font=small)
im.save(out/'02-routine.png')
# 3 farmer
im,d=base('FEATURE 02','Farmer & extension agent','Ask practical questions about crops or animals in plain language — including what changed on the leaves this week.')
d.rounded_rectangle((835,120,1165,600),radius=28,fill=CREAM)
d.text((875,155),'FARMER SUPPORT',fill=BG,font=tiny); d.text((875,205),'Ask about a crop',fill=DARK,font=bold)
d.rounded_rectangle((875,300,1125,405),radius=16,fill='#F1E8D7'); d.multiline_text((900,320),'What changed\non the leaves?',fill=DARK,font=small,spacing=5)
d.rounded_rectangle((875,450,1125,510),radius=15,fill=BG); d.text((932,468),'Ask Ikora',fill=CREAM,font=small)
im.save(out/'03-farmer.png')
# 4 health
im,d=base('FEATURE 03','Private health notes','Say what you are feeling and keep a personal record. The app’s boundary is explicit: a note is not a diagnosis.')
d.rounded_rectangle((835,120,1165,600),radius=28,fill=CREAM)
d.text((875,155),'PRIVATE HEALTH NOTES',fill=BG,font=tiny); d.text((875,205),'What are you',fill=DARK,font=bold); d.text((875,255),'feeling?',fill=DARK,font=bold)
d.rounded_rectangle((875,330,1125,415),radius=16,fill=SOFT); d.text((900,355),'Add a private note…',fill=GREY,font=small)
d.text((875,470),'This note is not a diagnosis.',fill=GREY,font=tiny)
im.save(out/'04-health.png')
# 5 sync
im,d=base('PRIVACY · SYNC','Private first, connected when ready.','The recovered build includes session and health-sync infrastructure. Notes can stay on the phone until the user chooses to connect.')
d.rounded_rectangle((835,140,1165,575),radius=28,fill=CREAM)
d.text((885,185),'YOUR NOTES',fill=BG,font=tiny)
for y,t in [(245,'Daily check-in'),(330,'Leaf question'),(415,'Personal reflection')]:
    d.rounded_rectangle((875,y,1125,y+55),radius=13,fill=SOFT); d.text((900,y+17),t,fill=DARK,font=small)
d.rounded_rectangle((875,500,1125,550),radius=14,fill=BG); d.text((952,515),'Sync when ready',fill=CREAM,font=tiny)
im.save(out/'05-close.png')
