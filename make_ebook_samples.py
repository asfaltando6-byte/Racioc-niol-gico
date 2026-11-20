from pathlib import Path
from math import atan2,cos,sin,pi
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as _HexColor
import fitz
from PIL import Image
ROOT=Path(__file__).parent;ASSETS=ROOT/'public/assets';W,H=840,1188
for w in (500,700,800):pdfmetrics.registerFont(TTFont(f'M{w}',str(ROOT/f'source-fonts/montserrat-{w}.ttf')))
def col(v):return _HexColor('#'+''.join(x*2 for x in v[1:]) if len(v)==4 else v)
BLUE='#1644ba';GREEN='#157b38';PURPLE='#7628b4';ORANGE='#ed581b';RED='#ce252e';INK='#162237';MUTED='#354256'
c=canvas.Canvas(str(ASSETS/'amostra-raciocinio-logico.pdf'),pagesize=A4)
c.setTitle('Raciocínio Lógico Visual - questões resolvidas em mapas mentais');c.setAuthor('Lógica Visual')
def rect(x,y,w,h,fill,stroke=None,r=0):
 c.setFillColor(col(fill));c.setStrokeColor(col(stroke or fill));c.setLineWidth(1)
 if r:c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=bool(stroke))
 else:c.rect(x,H-y-h,w,h,fill=1,stroke=bool(stroke))
def line(x1,y1,x2,y2,color='#b9cee9',width=2):
 c.setStrokeColor(col(color));c.setLineWidth(width);c.line(x1,H-y1,x2,H-y2)
def circle(x,y,r,fill,stroke=None):
 c.setFillColor(col(fill));c.setStrokeColor(col(stroke or fill));c.circle(x,H-y,r,fill=1,stroke=bool(stroke))
def txt(x,y,s,size=17,color=INK,weight=500,center=False,maxw=None):
 if maxw:
  sw=pdfmetrics.stringWidth(s,f'M{weight}',size)
  if sw>maxw:size*=maxw/sw
 c.setFillColor(col(color));c.setFont(f'M{weight}',size)
 if center:c.drawCentredString(x,H-y-size*.82,s)
 else:c.drawString(x,H-y-size*.82,s)
def paragraph(x,y,s,w,size=16,color=MUTED,weight=500,leading=23):
 for para in s.split('\n'):
  row=''
  for word in para.split():
   trial=(row+' '+word).strip()
   if pdfmetrics.stringWidth(trial,f'M{weight}',size)>w and row:
    txt(x,y,row,size,color,weight);y+=leading;row=word
   else:row=trial
  if row:txt(x,y,row,size,color,weight);y+=leading
 return y

def sketch_box(x,y,w,h,color,fill='#ffffff'):
 c.setStrokeColor(col(color));c.setFillColor(col(fill));c.setLineWidth(2.3)
 p=c.beginPath();p.moveTo(x+22,H-y)
 p.curveTo(x+w*.35,H-y-2,x+w*.7,H-y+2,x+w-22,H-y)
 p.curveTo(x+w-4,H-y,x+w,H-y-7,x+w,H-y-22)
 p.curveTo(x+w+1,H-y-h*.4,x+w-1,H-y-h*.75,x+w,H-y-h+22)
 p.curveTo(x+w,H-y-h+5,x+w-8,H-y-h,x+w-22,H-y-h)
 p.curveTo(x+w*.65,H-y-h-2,x+w*.3,H-y-h+1,x+22,H-y-h)
 p.curveTo(x+6,H-y-h,x,H-y-h+7,x,H-y-h+22)
 p.curveTo(x-1,H-y-h*.7,x+1,H-y-h*.3,x,H-y-22)
 p.curveTo(x,H-y-7,x+7,H-y,x+22,H-y);p.close()
 c.drawPath(p,fill=1,stroke=1)
def arrow(points,color):
 c.setStrokeColor(col(color));c.setLineWidth(3);p=c.beginPath();p.moveTo(points[0][0],H-points[0][1]);p.curveTo(*[v for xy in points[1:] for v in (xy[0],H-xy[1])]);c.drawPath(p)
 x,y=points[-1];a=atan2(y-points[-2][1],x-points[-2][0]);
 for d in (-.55,.55):line(x,y,x-12*cos(a+d),y-12*sin(a+d),color,3)
def person(x,y,color=BLUE,cross=False):
 circle(x,y,8,'#f2c4a6');rect(x-10,y+11,20,22,color,r=5);line(x-5,y+33,x-5,y+44,color,4);line(x+5,y+33,x+5,y+44,color,4)
 if cross:line(x-15,y+27,x+16,y-3,RED,3)
def bulb(x,y):
 circle(x,y,15,'#ffe68e',stroke='#d19b15');rect(x-6,y+13,12,6,'#b1841a',r=1);line(x-5,y+23,x+5,y+23,'#b1841a',2)
 for a in [-pi,-pi*.75,-pi*.5,-pi*.25,0]:line(x+22*cos(a),y+22*sin(a),x+28*cos(a),y+28*sin(a),'#cf9e28',2)
def mini_book(x,y):
 c.setFillColor(col('#f3f8ff'));c.setStrokeColor(col(BLUE));c.setLineWidth(2)
 p=c.beginPath();p.moveTo(x,H-y);p.lineTo(x-26,H-y-4);p.lineTo(x-26,H-y-32);p.lineTo(x,H-y-28);p.lineTo(x+26,H-y-32);p.lineTo(x+26,H-y-4);p.close();c.drawPath(p,fill=1,stroke=1)
 line(x,y,x,y+28,BLUE,1)
 for i,cc in enumerate([BLUE,GREEN,PURPLE]):line(x-21,y+8+i*7,x-6,y+10+i*7,cc,2);line(x+6,y+10+i*7,x+21,y+8+i*7,cc,2)
def cloud(cx,cy,labels):
 c.setFillColor(col('#ffffff'));c.setStrokeColor(col(BLUE));c.setLineWidth(3)
 p=c.beginPath();p.moveTo(cx-92,H-(cy-34))
 for pts in [(-118,-65,-57,-94,-31,-65),(-7,-96,62,-95,78,-58),(122,-64,141,-7,106,12),(130,50,82,82,49,62),(17,91,-49,86,-63,58),(-115,78,-137,28,-103,4),(-137,-14,-125,-51,-92,-34)]:
  p.curveTo(*[v for i in range(0,6,2) for v in (cx+pts[i],H-(cy+pts[i+1]))])
 p.close();c.drawPath(p,fill=1,stroke=1)
 mini_book(cx,cy-48)
 for i,s in enumerate(labels):txt(cx,cy-5+i*25,s,21,INK,800,True,maxw=190)

def panel(x,y,num,title,body,color,mini=None):
 sketch_box(x,y,304,220,color)
 circle(x+22,y+27,12,color);txt(x+22,y+18,str(num),17,'#fff',800,True)
 txt(x+43,y+17,title,17,color,800,maxw=244)
 end=paragraph(x+17,y+53,body,269,16,INK,leading=23)
 assert end<=y+210,(title,end,y)
 if mini=='people':
  for i in range(5):person(x+40+i*51,y+160,BLUE,i==4)
 elif mini=='table':
  for j,(t,cc) in enumerate([('P',BLUE),('Q',GREEN),('V → F',RED)]):
   rect(x+18+j*88,y+167,80,31,'#f0f5fe',r=5);txt(x+58+j*88,y+175,t,15,cc,800,True)
 elif mini=='connectives':
  rect(x+18,y+171,125,28,'#eef3ff',r=5);txt(x+80,y+177,'E = os dois',12,BLUE,700,True)
  rect(x+155,y+171,131,28,'#ebf7ed',r=5);txt(x+220,y+177,'OU = um basta',12,GREEN,700,True)
 elif mini=='venn':
  c.setFillColor(col('#e9f0ff'));c.setStrokeColor(col(BLUE));c.ellipse(x+45,H-y-209,x+257,H-y-137,fill=1,stroke=1)
  c.setFillColor(col('#def3df'));c.setStrokeColor(col(GREEN));c.ellipse(x+82,H-y-201,x+179,H-y-155,fill=1,stroke=1)
  txt(x+204,y+154,'B',15,BLUE,700,True);txt(x+130,y+171,'A',15,GREEN,800,True)
 elif mini=='switch':
  rect(x+18,y+170,268,29,'#f2edfb',r=5);txt(x+152,y+178,'P → Q  =  não P OU Q',13,PURPLE,700,True)
 elif mini=='demorgan':
  rect(x+18,y+170,268,29,'#f2edfb',r=5);txt(x+152,y+178,'E vira OU • OU vira E',13,PURPLE,700,True)

PAGES=[
 dict(topic='NEGAÇÃO DE PROPOSIÇÕES',question='Qual é a negação de “Todos os candidatos entregaram o documento”?',options=['A) Nenhum candidato entregou.','B) Pelo menos um candidato não entregou.','C) Nenhum candidato deixou de entregar.','D) Pelo menos um candidato entregou.'],cloud=['NEGAÇÃO','DE FRASES'],
 panels=[('INTERPRETE','A questão pede a NEGAÇÃO. Queremos uma frase que torne a afirmação original falsa.','people'),('APLIQUE A REGRA','TODOS vira PELO MENOS UM.\nA ação “entregou” passa a ser “não entregou”.',None),('RESOLVA','1. Encontre o “todos”.\n2. Troque por “pelo menos um”.\n3. Negue a ação.\nJunte as duas partes.',None),('POR QUE É B?','Se uma única pessoa não entregou, a frase “todos entregaram” já é falsa.\n“Nenhum entregou” afirma mais do que é necessário.',None)],macete='Para negar TODOS, basta UM contraexemplo. Não precisa afirmar que ninguém fez.',answer='B) Pelo menos um candidato não entregou o documento.'),
 dict(topic='TABELA-VERDADE DA CONDICIONAL',question='“Se Ana estuda, então Ana revisa.” Ana estuda, mas não revisa. Qual é o valor lógico da condicional?',options=['A) Verdadeiro.','B) Falso.','C) Não é possível avaliar.','D) Uma condicional nunca é falsa.'],cloud=['SE P,','ENTÃO Q'],
 panels=[('INTERPRETE','P: Ana estuda.\nQ: Ana revisa.\nA questão informa: P é V e Q é F.','table'),('APLIQUE A REGRA','P → Q só é falsa no caso V → F.\nNas outras três combinações, a condicional é verdadeira.',None),('RESOLVA','1. “Ana estuda” é V.\n2. “Ana revisa” é F.\n3. Use a linha V → F.\nO resultado é F.',None),('POR QUE É B?','A primeira parte aconteceu e a segunda não. É justamente a única combinação que torna a condicional falsa.',None)],macete='A condicional só falha em V → F: a condição foi atendida, mas a consequência não ocorreu.',answer='B) Falso: P é verdadeira e Q é falsa.'),
 dict(topic='CONECTIVOS: E / OU',question='Considere P verdadeira e Q falsa. Qual das expressões abaixo é verdadeira?',options=['A) P e Q.','B) P ou Q (OU inclusivo).','C) Não P.','D) Q.'],cloud=['CONECTIVOS','LÓGICOS'],
 panels=[('INTERPRETE','P é V e Q é F.\nOs valores são os mesmos em todas as opções; o conectivo muda.','connectives'),('APLIQUE A REGRA','E exige as duas partes V.\nOU inclusivo exige pelo menos uma parte V.\nNÃO inverte o valor.',None),('RESOLVA','A: V e F = F.\nB: V ou F = V.\nC: não V = F.\nD: Q já é F.',None),('POR QUE É B?','O OU inclusivo aceita uma parte verdadeira. P é V, portanto a expressão é V mesmo com Q falsa. Só a opção B é verdadeira.',None)],macete='E exige os DOIS. OU inclusivo aceita UM verdadeiro e também aceita os dois.',answer='B) P ou Q: V ou F resulta em verdadeiro.'),
 dict(topic='CONJUNTOS E DIAGRAMAS LÓGICOS',question='Todo analista é servidor. Joana é analista. Qual conclusão decorre dessas informações?',options=['A) Joana é servidora.','B) Todo servidor é analista.','C) Joana não é servidora.','D) Nenhuma conclusão é possível.'],cloud=['CONJUNTOS','E INCLUSÃO'],
 panels=[('INTERPRETE','A = analistas. B = servidores.\n“Todo A é B” coloca A inteiramente dentro de B.','venn'),('APLIQUE A REGRA','Quem pertence a A também pertence a B.\nO caminho inverso não é garantido: pode haver B fora de A.',None),('RESOLVA','1. Joana pertence a A.\n2. Todo A está dentro de B.\n3. Portanto, Joana pertence a B.\nB é o grupo dos servidores.',None),('POR QUE É A?','A conclusão acompanha a inclusão do desenho. Já “todo servidor é analista” inverte a relação e não foi afirmado no enunciado.',None)],macete='Todo A é B? Desenhe A DENTRO de B. Isso permite ir de A para B, sem garantir a volta.',answer='A) Joana é servidora.'),
 dict(topic='EQUIVALÊNCIA DA CONDICIONAL',question='Qual frase equivale a “Se o documento foi enviado, então o cadastro está completo”?',options=['A) Se o cadastro está completo, o documento foi enviado.','B) O documento não foi enviado ou o cadastro está completo.','C) O documento foi enviado e o cadastro está incompleto.','D) O documento não foi enviado e o cadastro está completo.'],cloud=['FRASES','EQUIVALENTES'],
 panels=[('INTERPRETE','P: documento enviado.\nQ: cadastro completo.\nA frase original tem a forma P → Q.','switch'),('APLIQUE A REGRA','P → Q equivale a NÃO P OU Q.\nNegue a primeira parte, mantenha a segunda e use OU inclusivo.',None),('RESOLVA','1. NÃO P: documento não enviado.\n2. OU: conectivo da equivalência.\n3. Q: cadastro completo.\nJunte as partes.',None),('POR QUE É B?','As duas formas só são falsas quando P é V e Q é F. Como coincidem em todas as linhas da tabela, são equivalentes.',None)],macete='Na condicional: NEGA a primeira, MANTÉM a segunda e coloca OU entre elas.',answer='B) Documento não enviado OU cadastro completo.'),
 dict(topic='LEIS DE DE MORGAN',question='Qual é a negação de “O candidato estudou e fez a revisão”?',options=['A) Não estudou e não fez a revisão.','B) Não estudou ou não fez a revisão.','C) Estudou ou fez a revisão.','D) Estudou e não fez a revisão.'],cloud=['NEGAÇÃO','COM E / OU'],
 panels=[('INTERPRETE','A frase tem duas partes ligadas por E. A negação vale para a expressão inteira, não só para uma parte.','demorgan'),('APLIQUE A REGRA','Negue a primeira parte.\nNegue a segunda parte.\nTroque E por OU.\nOs três movimentos são juntos.',None),('RESOLVA','1. “Estudou” → “não estudou”.\n2. E → OU.\n3. “Fez a revisão” → “não fez a revisão”.',None),('POR QUE É B?','Para negar que as duas ações ocorreram, basta uma delas não ter ocorrido. A opção A exige que ambas falhem e é forte demais.',None)],macete='De Morgan: NEGA, NEGA e TROCA. E vira OU; OU vira E. Não deixe nenhuma parte sem negar.',answer='B) Não estudou OU não fez a revisão.')
]
for n,d in enumerate(PAGES,1):
 c.saveState();c.scale(A4[0]/W,A4[1]/H)
 rect(0,0,W,H,'#fffefa')
 for y in range(40,1160,25):line(35,y,817,y,'#e8edf4',.65)
 line(44,14,44,1170,'#efb4b7',1)
 # Notebook binding, kept outside the writing area.
 for y in range(55,1140,56):
  circle(13,y,6,'#29313b');c.setStrokeColor(col('#737b84'));c.setLineWidth(4)
  c.arc(-19,H-y-8,17,H-y+8,startAng=15,extent=330)
 txt(65,23,'LÓGICA VISUAL',12,BLUE,800);txt(650,23,f'MAPA {n:02} • QUESTÃO RESOLVIDA',10,MUTED,700,True,maxw=220)
 txt(420,60,d['topic'],24,INK,800,True,maxw=705)
 sketch_box(65,103,710,210,BLUE,'#f8fbff')
 rect(79,115,91,24,BLUE,r=11);txt(124,120,'QUESTÃO',11,'#fff',800,True)
 paragraph(83,149,d['question'],674,17,INK,700,leading=22)
 for i,option in enumerate(d['options']):
  x=83+(i%2)*350;y=223+(i//2)*42
  paragraph(x,y,option,329,13.5,INK,500,leading=17)
 # Colored branches connect the explanation boxes to the central idea.
 arrow([(357,587),(299,572),(237,603),(218,558)],BLUE)
 arrow([(483,587),(545,568),(608,600),(622,558)],GREEN)
 arrow([(355,668),(296,697),(237,678),(218,706)],ORANGE)
 arrow([(485,668),(548,697),(608,678),(622,706)],PURPLE)
 arrow([(420,698),(420,777),(420,879),(420,948)],RED)
 for (x,y),(title,body,mini),color,num in zip([(65,341),(471,341),(65,709),(471,709)],d['panels'],[BLUE,GREEN,ORANGE,PURPLE],[1,2,3,4]):
  panel(x,y,num,title,body,color,mini)
 cloud(420,625,d['cloud'])
 sketch_box(65,953,710,112,'#d5a819','#fff5b8');bulb(100,1001)
 circle(151,977,10,RED);txt(151,968,'5',14,'#fff',800,True)
 txt(170,967,'MACETE PARA LEMBRAR',17,'#90610c',800)
 paragraph(139,997,d['macete'],612,15.5,'#765315',500,leading=22)
 rect(65,1085,710,49,'#e6f4e9',stroke='#97c7a2',r=8)
 circle(88,1109,11,GREEN);line(83,1109,87,1113,'#fff',2);line(87,1113,95,1104,'#fff',2)
 txt(113,1100,d['answer'],15,GREEN,800,maxw=638)
 txt(420,1153,'QUESTÃO → REGRA → RESOLUÇÃO → POR QUÊ',11,BLUE,700,True)
 txt(799,1153,f'{n:02}',11,BLUE,800,True)
 c.restoreState();c.showPage()
c.save();pdf=fitz.open(ASSETS/'amostra-raciocinio-logico.pdf')
for i,page in enumerate(pdf):
 pix=page.get_pixmap(matrix=fitz.Matrix(2,2),alpha=False)
 im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
 im.save(ASSETS/f'pagina-mapa-{i+1}.webp','WEBP',quality=92,method=6)
 if i==0:im.save('/tmp/mapa-questao-review.png')
print('Seis páginas com questões no topo e resolução em mapas mentais geradas.')
