"""Regenerate webfont subsets without changing current glyph outlines or metrics.
Requires fonttools[woff] (Brotli). Site build itself uses the committed WOFF2 files.
"""
from pathlib import Path
import sys,re,json
from html import unescape
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.pens.recordingPen import DecomposingRecordingPen
root=Path(__file__).resolve().parent.parent
text=''.join((root/'src'/f).read_text() for f in ['index.html','styles.css','app.js'])
characters=set(unescape(text))|{chr(i) for i in range(32,256)}|set('✓−×…→')
result=[]
for weight in (400,500,600,700,800,900):
 source=root/f'source-fonts/montserrat-{weight}.ttf'
 old=TTFont(source);new=TTFont(source)
 opt=subset.Options();opt.recalc_timestamp=False;opt.hinting=True
 sub=subset.Subsetter(options=opt);sub.populate(text=''.join(sorted(characters)));sub.subset(new)
 oldmap=old.getBestCmap();newmap=new.getBestCmap();ogs=old.getGlyphSet();ngs=new.getGlyphSet()
 checked=0
 for ch in characters:
  code=ord(ch)
  if code not in oldmap:continue
  assert code in newmap,(weight,ch)
  a,b=oldmap[code],newmap[code]
  assert old['hmtx'].metrics[a]==new['hmtx'].metrics[b],(weight,ch,'metrics')
  po,pn=DecomposingRecordingPen(ogs),DecomposingRecordingPen(ngs)
  ogs[a].draw(po);ngs[b].draw(pn)
  assert po.value==pn.value,(weight,ch,'outline')
  checked+=1
 out=root/f'public/assets/fonts/montserrat-{weight}.woff2';new.flavor='woff2';new.save(out)
 previous=(root/f'public/assets/fonts/montserrat-{weight}.woff').stat().st_size
 result.append({'weight':weight,'before':previous,'after':out.stat().st_size,'glyphs_verified':checked})
(root/'font-optimization.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
