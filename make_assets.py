from pathlib import Path
from html import escape
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
p=Path(__file__).parent/'public/assets'
fonts={w:TTFont(Path(__file__).parent/f'source-fonts/montserrat-{w}.ttf') for w in (500,700,800)}
def text(x,y,s,size=22,color='#17233c',weight=500,anchor='start',maxw=None):
 f=fonts[weight];gs=f.getGlyphSet();cm=f.getBestCmap();upm=f['head'].unitsPerEm
 width=sum(gs[cm.get(ord(c),'.notdef')].width for c in s)*size/upm
 if maxw and width>maxw:size*=maxw/width;width=maxw
 if anchor=='middle':x-=width/2
 if anchor=='end':x-=width
 paths=[];dx=0
 for c in s:
  gn=cm.get(ord(c),'.notdef');pen=SVGPathPen(gs);gs[gn].draw(pen)
  d=pen.getCommands()
  if d:paths.append(f'<path d="{d}" transform="translate({dx} 0)"/>')
  dx+=gs[gn].width
 return f'<g fill="{color}" transform="translate({x:.2f} {y}) scale({size/upm:.6f} {-size/upm:.6f})" aria-label="{escape(s,quote=True)}">'+''.join(paths)+'</g>'
def line(x1,y1,x2,y2,c='#adc2e8',w=2):return f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{c}" stroke-width="{w}"/>'
def pill(x,y,w,label,c):return f'<rect x="{x}" y="{y}" width="{w}" height="35" rx="17" fill="{c}"/>'+text(x+w/2,y+23,label,13,'#fff',700,'middle',w-20)
def card(x,y,w,h,title,lines,c='#2861ee',badge=None):
 s=f'<rect x="{x}" y="{y+4}" width="{w}" height="{h}" rx="14" fill="#183055" opacity=".04"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="white" stroke="{c}" stroke-opacity=".30"/><rect x="{x}" y="{y+17}" width="4" height="28" rx="2" fill="{c}"/>'
 s+=text(x+20,y+35,title,20,c,800,maxw=w-40)
 for i,l in enumerate(lines):s+=text(x+20,y+69+28*i,l,17,'#43536c',500,maxw=w-40)
 if badge:s+=pill(x+20,y+h-44,w-40,badge,c)
 return s
def root(label,sub,c='#2861ee'):
 return f'<rect x="355" y="165" width="370" height="86" rx="15" fill="{c}"/>'+text(540,200,label,24,'#fff',800,'middle',330)+text(540,228,sub,14,'#eef5ff',500,'middle',330)
def example(title,lines,c='#008465'):
 return card(44,622,992,135,title,lines,c)
def base(n,title,sub,body):
 s='<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="810" viewBox="0 0 1080 810"><rect width="1080" height="810" rx="12" fill="#f7f9fd"/><path d="M0 0H1080V10H0Z" fill="#2861ee"/>'
 s+='<defs><pattern id="dots" x="0" y="0" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="#dce5f3"/></pattern></defs><rect y="160" width="1080" height="450" fill="url(#dots)"/>'
 s+=text(44,47,'LÓGICA VISUAL  /  MAPAS PARA CONCURSOS',12,'#2861ee',700)+text(1036,47,f'AMOSTRA {n:02}',12,'#73839a',700,'end')
 s+=text(540,99,title,34,'#12223d',800,'middle',980)+text(540,132,sub,16,'#697b95',500,'middle',980)+body
 s+=line(44,780,1036,780,'#dde5f1',1)+text(44,800,'ENTENDA A REGRA • ACOMPANHE O EXEMPLO • PRATIQUE',10,'#73839a',700)+text(1036,800,'AMOSTRA ILUSTRATIVA',10,'#73839a',500,'end')+'</svg>'
 (p/f'mapa-{n}.svg').write_text(s)
# Quantifiers and negation
b=root('NEGAÇÃO','Procure uma situação que torne a frase falsa.')
b+=line(540,251,540,270)+line(285,270,795,270)+line(285,270,285,287)+line(795,270,795,287)
b+=card(44,287,482,143,'TODOS → PELO MENOS UM NÃO',['Todos os candidatos estudaram.','Negação: pelo menos um não estudou.'])
b+=card(554,287,482,143,'NENHUM → PELO MENOS UM',['Nenhum candidato estudou.','Negação: pelo menos um estudou.'],'#7654c3')
b+=card(44,450,482,143,'ALGUM → NENHUM',['Algum candidato estudou.','Negação: nenhum candidato estudou.'],'#008465')
b+=card(554,450,482,143,'EXISTE UM QUE NÃO → TODOS',['Existe um candidato que não estudou.','Negação: todos os candidatos estudaram.'],'#b3750c')
b+=example('COMO PENSAR NA QUESTÃO',['Para negar “Todos chegaram”, basta um caso contrário: “Pelo menos um não chegou”.','Atenção: “Nenhum chegou” é uma afirmação mais forte e não é a negação correta.'])
base(1,'Negação de proposições','Troque o quantificador e negue a propriedade de forma correta.',b)
# Truth table
b=root('SE P, ENTÃO Q','Falsa somente quando P é V e Q é F.')
b+=card(44,281,550,318,'TABELA-VERDADE DA CONDICIONAL',[])
for i,(label,x) in enumerate([('P',140),('Q',300),('P implica Q',475)]):b+=text(x,363,label,18,'#2861ee',700,'middle',180)
for i,row in enumerate([('V','V','V'),('V','F','F'),('F','V','V'),('F','F','V')]):
 y=377+i*49;b+=f'<rect x="66" y="{y}" width="505" height="43" rx="7" fill="'+('#fff0e9' if i==1 else '#f0f5fc')+'"/>'
 for x,l in zip([140,300,475],row):b+=text(x,y+28,l,21,'#ad4e27' if i==1 else '#304660',700,'middle')
b+=card(622,281,414,143,'LEIA COMO UMA CONDIÇÃO',['P: Ana estuda.','Q: Ana é aprovada.'],'#7654c3')
b+=card(622,444,414,155,'QUANDO É FALSA?',['Ana estuda, mas não é aprovada.','P é verdadeira e Q é falsa.','Essa é a combinação V → F.'],'#b3750c')
b+=example('NÃO CONFUNDA CONDICIONAL COM CAUSA',['A tabela avalia os valores lógicos de P e Q. Ela não afirma que estudar garante aprovação.','Quando P é falsa, a condicional é verdadeira, independentemente do valor de Q.'])
base(2,'Tabela-verdade da condicional','Acompanhe as quatro combinações e destaque o único caso falso.',b)
# Connectives
b=root('CONECTIVOS LÓGICOS','A palavra de ligação muda a regra aplicada.')
b+=line(540,251,540,270)+line(285,270,795,270)+line(285,270,285,287)+line(795,270,795,287)
b+=card(44,287,482,143,'E • CONJUNÇÃO',['Verdadeira somente se as duas partes são V.','Exemplo: V e F resulta em F.'])
b+=card(554,287,482,143,'OU • DISJUNÇÃO INCLUSIVA',['Verdadeira se pelo menos uma parte é V.','Exemplo: V ou F resulta em V.'],'#008465')
b+=card(44,450,482,143,'NÃO • NEGAÇÃO',['Inverte o valor lógico da proposição.','Se P é V, então não P é F.'],'#7654c3')
b+=card(554,450,482,143,'SE… ENTÃO • CONDICIONAL',['Falsa somente no caso V → F.','Nas outras combinações, é verdadeira.'],'#b3750c')
b+=example('APLIQUE A REGRA DO CONECTIVO',['Considere P verdadeira e Q falsa: “P e Q” é falsa; “P ou Q” é verdadeira.','Os valores de P e Q são os mesmos. O conectivo é que muda o resultado.'])
base(3,'Conectivos: uma regra para cada ligação','Identifique a operação antes de avaliar o valor lógico da frase.',b)
# Sets
b=root('TODO A É B','O conjunto A está inteiramente dentro de B.')
b+=card(44,281,490,318,'VISUALIZE A INCLUSÃO',[])
b+='<ellipse cx="289" cy="463" rx="192" ry="110" fill="#e8efff" stroke="#2861ee" stroke-width="2"/><ellipse cx="289" cy="481" rx="105" ry="58" fill="#daf3e9" stroke="#008465" stroke-width="2"/>'
b+=text(289,389,'B • servidores',20,'#2861ee',700,'middle')+text(289,479,'A • analistas',18,'#008465',700,'middle')
b+=card(562,281,474,145,'O QUE FOI AFIRMADO',['Todos os analistas são servidores.','Quem está em A também está em B.'])
b+=card(562,446,474,153,'A INVERSA NÃO É GARANTIDA',['Não podemos concluir que todo servidor','é analista. B pode conter outros elementos.'],'#b3750c')
b+=example('USE O DIAGRAMA PARA TESTAR A CONCLUSÃO',['Se Joana é analista, então Joana é servidora. Essa conclusão acompanha a inclusão.','Se Joana é servidora, ainda não sabemos se ela é analista.'])
base(4,'Conjuntos e diagramas lógicos','Transforme uma relação entre grupos em uma imagem fácil de consultar.',b)
# Equivalences
b=root('MESMO VALOR LÓGICO','Frases diferentes podem expressar a mesma condição.')
b+=card(44,281,482,145,'CONDICIONAL ORIGINAL',['Se P, então Q.','Exemplo: se estudo, então reviso.'])
b+=card(554,281,482,145,'FORMA EQUIVALENTE',['Não P ou Q.','Exemplo: não estudo ou reviso.'],'#008465')
b+=line(526,353,554,353,'#008465',3)
b+=card(44,446,482,153,'CONTRAPOSITIVA',['Se não Q, então não P.','Se não reviso, então não estudo.','Também equivale à condicional original.'],'#7654c3')
b+=card(554,446,482,153,'CUIDADO COM A INVERSÃO',['“Se Q, então P” não é equivalente.','Se reviso, então estudo: a direção mudou.','Trocar P e Q não preserva a regra.'],'#b3750c')
b+=example('COMO CONFERIR UMA EQUIVALÊNCIA',['Compare as tabelas-verdade: as expressões equivalentes têm os mesmos resultados','em todas as combinações de valores de P e Q.'])
base(5,'Equivalências da condicional','Compare a frase original com duas formas que preservam seu valor lógico.',b)
# DeMorgan
b=root('LEIS DE DE MORGAN','Negue cada parte e troque o conectivo.')
b+=card(44,281,482,145,'NEGAÇÃO DE “P E Q”',['Resultado: não P ou não Q.','O conectivo E se transforma em OU.'])
b+=card(554,281,482,145,'EXEMPLO APLICADO',['Original: estudo e reviso.','Negação: não estudo ou não reviso.'],'#008465')
b+=card(44,446,482,153,'NEGAÇÃO DE “P OU Q”',['Resultado: não P e não Q.','O conectivo OU se transforma em E.'],'#7654c3')
b+=card(554,446,482,153,'EXEMPLO APLICADO',['Original: estudo ou reviso.','Negação: não estudo e não reviso.'],'#b3750c')
b+=example('CHECKLIST DA NEGAÇÃO',['Negou a primeira parte? Negou a segunda? Trocou E por OU, ou OU por E?','Atenção: negar só uma das partes não aplica corretamente a lei de De Morgan.'])
base(6,'Negação de conectivos: De Morgan','Duas transformações fundamentais para interpretar as questões.',b)
print('6 mapas detalhados gerados em Montserrat.')
