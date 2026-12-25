from PIL import Image,ImageDraw,ImageFont
W,H=1640,900
im=Image.new('RGB',(W,H),'#f4f6f9');d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def t(x,y,s,size=24,color='#152536',b=False):d.text((x,y),s,font=ImageFont.truetype(bold if b else font,size),fill=color)
def box(x,y,w,h,fill='#ffffff',outline='#dce5ed',r=10):d.rounded_rectangle((x,y,x+w,y+h),radius=r,fill=fill,outline=outline,width=2)
d.rectangle((0,0,W,90),fill='#17334c');t(36,26,'Контроль договоров',32,'white',True);t(1050,32,'АРМ куратора · демонстрационный режим',22,'white')
d.rectangle((0,90,265,H),fill='white');box(16,120,230,60,'#e2eef8','#e2eef8');t(32,137,'Реестр договоров',20,'#164e78',True);t(32,212,'Обязательства');t(32,273,'Отчётность');t(32,360,'Учебные данные',18,'#54687b')
t(300,120,'Реестр договоров',38,b=True);t(300,174,'Контроль сроков, ответственных лиц и результатов исполнения',22,'#54687b')
for i,(l,v,col) in enumerate([('Действующих договоров','3','#152536'),('Обязательств в работе','4','#152536'),('Просрочено','1','#a02f2d')]):
 x=300+i*430;box(x,225,400,120);t(x+24,246,l,22);t(x+24,280,v,40,col,True)
box(300,380,460,56);t(318,396,'Поиск по номеру или контрагенту',20,'#54687b');box(780,380,250,56);t(800,396,'Все статусы  ▾',22);box(1050,380,205,56,'#1b628b','#1b628b');t(1068,395,'+ Договор',23,'white',True)
box(300,470,1290,365)
cols=[325,510,810,1030,1230,1420]
d.rectangle((315,483,1575,537),fill='#edf2f6')
for x,l in zip(cols,['Номер','Контрагент','Куратор','Дата','Статус','Действие']):t(x,500,l,21,b=True)
for j,row in enumerate([['Д-026/26','ООО «Вектор»','А. Смирнов','20.11.2026','Действует'],['Д-031/26','ООО «Сфера»','Е. Орлова','28.11.2026','Действует'],['Д-033/26','ООО «Меридиан»','А. Смирнов','01.12.2026','Действует'],['Д-019/26','ООО «Профит»','Е. Орлова','10.10.2026','Исполнен']]):
 y=551+j*60
 for i,s in enumerate(row):
  if i==4:box(cols[i]-6,y-4,164,40,'#e6f3eb','#e6f3eb',6);t(cols[i],y+3,s,20,'#246246')
  else:t(cols[i],y+3,s,20)
 box(cols[-1]-5,y-3,135,40);t(cols[-1]+8,y+5,'Открыть',19);d.line((318,y+48,1572,y+48),fill='#e1e6eb',width=2)
t(326,806,'Записей: 4',18,'#536b7d')
from pathlib import Path
im.save(Path(__file__).resolve().parent/'10_ui.png')
