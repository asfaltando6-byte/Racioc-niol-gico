import assert from 'node:assert/strict';
import { readFile, stat, readdir } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import path from 'node:path';
import vm from 'node:vm';
const html=await readFile('dist/index.html','utf8');
const manifest=JSON.parse(await readFile('dist/asset-manifest.json','utf8'));
const hash=b=>createHash('sha256').update(b).digest('hex');
let images=0;
for(const [source,target] of Object.entries(manifest)){
 const [a,b]=await Promise.all([readFile(path.join('public',source)),readFile(path.join('dist',target))]);
 assert.equal(hash(a),hash(b),`Asset changed: ${source}`);
 if(/\.(webp|png|jpg|svg)$/.test(source))images++;
}
const refs=[...html.matchAll(/(?:src|href)="([^"]+)"/g)].map(m=>m[1]);
for(const ref of refs){if(/^(https?:|#|data:)/.test(ref))continue;await stat(path.join('dist',ref.split('?')[0]));}
for(const m of html.matchAll(/url\(([^)]+)\)/g)){const ref=m[1].replace(/["']/g,'');if(!ref.startsWith('data:'))await stat(path.join('dist',ref));}
assert(!/<link[^>]+rel="stylesheet"/.test(html),'Render-blocking stylesheet remains');
assert(!/<script[^>]+src=[^>]+(?<!defer)>/.test(html),'Parser-blocking external script remains');
assert(html.includes('https://pay.wiapy.com/6b006e8e1d7e7de75cf781b1'));
assert(html.includes('100 questões guiadas'));
assert(html.includes('R$ 27,00'));
assert(!html.includes('27,90'));
assert.equal((html.match(/class="sample-carousel-slide"/g)||[]).length,8);
const preview=html.match(/<section id="sec-02">([\s\S]*?)<\/section>/)[1];
assert(!/<button|<a |<p[ >]/.test(preview));
assert(!/Pausar carrossel|Abrir amostra em PDF|10 páginas de amostra/.test(html));
assert(html.includes('100 mapas visuais com questões guiadas'));
assert.deepEqual([...html.matchAll(/<section id="([^"]+)"/g)].map(m=>m[1]),['sec-01','sec-02','sec-vsl','sec-14','sec-16','sec-15']);
assert(!/SEU-LINK|\[PREÇO\]|amostra1\.svg|author\.svg|30 [Dd]ias|OFERTA ENCERRA|Acesso Vitalício/.test(html));
assert.equal((html.match(/id="meta-pageview"/g)||[]).length,1);
const pixel=html.match(/<script id="meta-pageview">([\s\S]*?)<\/script>/)[1];
const window={};let loaders=0;
const document={createElement:()=>({}),getElementsByTagName:()=>[{parentNode:{insertBefore:()=>loaders++}}]};
vm.runInNewContext(pixel,{window,document});vm.runInNewContext(pixel,{window,document});
const calls=window.fbq.queue.map(a=>Array.from(a));
assert.equal(loaders,1);assert.equal(calls.filter(c=>c[0]==='trackSingle').length,1);
assert(calls.some(c=>c[0]==='trackSingle'&&c[1]==='1460916306180181'&&c[2]==='PageView'));
assert(calls.some(c=>c[0]==='set'&&c[1]==='autoConfig'&&c[2]===false));
assert(window.fbq.disablePushState);
const config=JSON.parse(await readFile('vercel.json','utf8'));
assert.equal(config.outputDirectory,'dist');assert.equal(config.framework,null);
console.log(`Verified: ${images} image files byte-identical, every asset present, checkout intact, one PageView, Vercel configuration valid.`);
