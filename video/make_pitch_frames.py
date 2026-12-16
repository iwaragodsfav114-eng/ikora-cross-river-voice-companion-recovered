from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import textwrap
out=Path('/home/ubuntu/ikora-repo/video/pitch-frames'); out.mkdir(parents=True,exist_ok=True)
W,H=1280,720
BG='#15594C'; CREAM='#FFF9ED'; MINT='#B9D6C8'; DARK='#113E36'; SOFT='#E5EEE8'; GREY='#687076'; GOLD='#F1C66A'
try:
    bold=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',38)
    med=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',25)
    small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19)
    tiny=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
except: bold=med=small=tiny=ImageFont.load_default()
def shell(kicker,title,sub,step):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.text((65,45),kicker,fill=MINT,font=tiny); d.text((65,78),title,fill=CREAM,font=bold)
    d.multiline_text((65,138),textwrap.fill(sub,43),fill='#D8E7DE',font=small,spacing=7)
    d.text((65,645),step,fill=MINT,font=tiny)
    d.rounded_rectangle((790,28,1215,692),radius=32,fill='#0F493E',outline='#2D7566',width=2)
    return im,d
def phone(d, title, prompt, button, response=None, note=None):
    d.rounded_rectangle((840,55,1165,665),radius=28,fill=CREAM)
    d.text((875,85),'IKORA',fill=BG,font=tiny); d.text((875,120),title,fill=DARK,font=med)
    d.rounded_rectangle((875,190,1130,285),radius=15,fill='#F1E8D7')
    d.multiline_text((895,208),prompt,fill=DARK,font=small,spacing=5)
    if response:
        d.rounded_rectangle((875,315,1130,410),radius=15,fill=SOFT)
        d.multiline_text((895,333),response,fill=DARK,font=small,spacing=5)
    if note:
        d.text((875,435),note,fill=GREY,font=tiny)
    d.rounded_rectangle((875,510,1130,565),radius=14,fill=BG)
    d.text((955,527),button,fill=CREAM,font=tiny)
# 1
im,d=shell('IKORA · CROSS RIVER','Support should start with a voice.','A focused companion for everyday questions, reflection, and practical support — built around the way people naturally speak.', '01  /  THE HOOK')
phone(d,'What do you need today?','Tap the prompt and say what you need.','Start with your voice',note='Voice-first • Simple • Private')
im.save(out/'01-hook.png')
# 2
im,d=shell('LIVE SESSION · 01','From a prompt to a plan','The user starts with one sentence. Ikora turns it into a lightweight daily check-in instead of a complicated form.', '02  /  DAILY ROUTINE')
phone(d,'Daily routine','I need help planning\nmy day.','Daily routine',response='Let’s make a simple plan\nfor today.',note='Tap → type or speak → receive a response')
im.save(out/'02-routine-live.png')
# 3
im,d=shell('LIVE SESSION · 02','Practical help in plain language','For farmers and extension agents, the interaction starts with the question they would actually ask.', '03  /  FARMER SUPPORT')
phone(d,'Farmer support','What changed on\nthe leaves this week?','Ask Ikora',response='Describe the crop, the change,\nand when you first noticed it.',note='Crop and animal questions')
im.save(out/'03-farmer-live.png')
# 4
im,d=shell('LIVE SESSION · 03','A private place to reflect','The user can say what they are feeling, save a personal note, and keep the boundary clear.', '04  /  PRIVATE HEALTH NOTES')
phone(d,'Private health notes','I have felt tired\ntoday.','Save privately',response='Your note is saved privately.',note='This note is not a diagnosis.')
im.save(out/'04-health-live.png')
# 5
im,d=shell('PRIVACY · SYNC','Private first. Connected when ready.','Notes remain on the phone until the user chooses to sync. The connected path is visible, but never forced.', '05  /  SYNC BOUNDARY')
d.rounded_rectangle((840,55,1165,665),radius=28,fill=CREAM); d.text((875,90),'YOUR NOTES',fill=BG,font=tiny)
for y,t in [(160,'Daily check-in'),(245,'Leaf question'),(330,'Personal reflection')]:
    d.rounded_rectangle((875,y,1130,y+56),radius=13,fill=SOFT); d.text((900,y+18),t,fill=DARK,font=small)
d.rounded_rectangle((875,465,1130,525),radius=15,fill=BG); d.text((945,485),'Sync when ready',fill=CREAM,font=small)
d.text((875,565),'User-controlled connection',fill=GREY,font=tiny)
im.save(out/'05-sync.png')
# 6
im,d=shell('IKORA · CROSS RIVER','One voice prompt. One useful next step.','Ikora brings routine support, farming questions, and private reflection into one approachable companion.', '06  /  THE CLOSE')
d.rounded_rectangle((840,120,1165,570),radius=28,fill=CREAM)
d.text((900,180),'IKORA',fill=BG,font=bold); d.text((900,250),'Routine',fill=DARK,font=med); d.text((900,300),'Farming',fill=DARK,font=med); d.text((900,350),'Reflection',fill=DARK,font=med)
d.rounded_rectangle((900,455,1110,515),radius=15,fill=BG); d.text((965,475),'Explore the app',fill=CREAM,font=small)
im.save(out/'06-close.png')
