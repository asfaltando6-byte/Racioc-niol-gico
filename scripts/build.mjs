import { readFile, writeFile, readdir, mkdir, rm, copyFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { transform } from 'esbuild';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const out=path.join(root,'dist');
const hash=data=>createHash('sha256').update(data).digest('hex').slice(0,12);
const manifest={};
await rm(out,{recursive:true,force:true});
await mkdir(path.join(out,'assets'),{recursive:true});
async function copyAssets(dir){
 for(const entry of (await readdir(dir,{withFileTypes:true})).sort((a,b)=>a.name.localeCompare(b.name))){
  const full=path.join(dir,entry.name);
  if(entry.isDirectory()){await copyAssets(full);continue;}
  const relative=path.relative(path.join(root,'public'),full).split(path.sep).join('/');
  const bytes=await readFile(full),ext=path.extname(relative);
  const dest=relative.slice(0,-ext.length)+'.'+hash(bytes)+ext;
  manifest[relative]=dest;
  await mkdir(path.dirname(path.join(out,dest)),{recursive:true});
  await copyFile(full,path.join(out,dest));
 }
}
await copyAssets(path.join(root,'public/assets'));
function replaceAssets(text){
 for(const [before,after] of Object.entries(manifest).sort((a,b)=>b[0].length-a[0].length))text=text.replaceAll(before,after);
 return text;
}
const cssSource=replaceAssets(await readFile(path.join(root,'src/styles.css'),'utf8'));
const css=(await transform(cssSource,{loader:'css',minify:true,target:'chrome90',legalComments:'none'})).code.trim();
const app=(await transform(replaceAssets(await readFile(path.join(root,'src/app.js'),'utf8')),{loader:'js',minify:true,target:'es2020',legalComments:'none'})).code.trim();
const pixel=(await transform(await readFile(path.join(root,'src/pageview.js'),'utf8'),{loader:'js',minify:true,target:'es2020',legalComments:'none'})).code.trim();
const appPath=`assets/app.${hash(app)}.js`;
await writeFile(path.join(out,appPath),app);
await writeFile(path.join(out,`assets/styles.${hash(css)}.css`),css);
let html=await readFile(path.join(root,'src/index.html'),'utf8');
html=html.replace(/<link rel="preload" href="assets\/fonts\/montserrat-800\.woff"[^>]*>\s*/,'');
html=html.replace(/<link rel="stylesheet" href="styles\.css[^\"]*">/,`<style>${css}</style>`);
html=html.replace(/<script src="app\.js[^\"]*" defer><\/script>/,`<script src="${appPath}" defer></script>`);
html=html.replace(/<script src="pageview\.js"><\/script>\s*/,'');
const hints=[
 `<link rel="preload" as="image" href="${manifest['assets/kit-mockup-transparent-v5.webp']}" fetchpriority="high">`,
 ...[900,800,400].map(w=>`<link rel="preload" href="${manifest[`assets/fonts/montserrat-${w}.woff2`]}" as="font" type="font/woff2" crossorigin>`),
 '<link rel="preconnect" href="https://connect.facebook.net" crossorigin>',
 '<link rel="dns-prefetch" href="https://www.facebook.com">',
 `<script id="meta-pageview">${pixel}</script>`
].join('\n');
html=html.replace('<link rel="icon"',hints+'\n<link rel="icon"');
html=replaceAssets(html);
html=html.replace(/<img\b([^>]*?)>/g,(whole,attrs)=>{
 if(attrs.includes('id="zoom-image"'))return '<img'+attrs.replace(/\s+src="[^"]*"/,'')+'>';
 if(!attrs.includes('src="assets/'))return whole;
 attrs=attrs.replace(/\s+(decoding|fetchpriority|loading)="[^"]*"/g,'');
 const hero=/id="hero-mockup(?:-desktop)?"/.test(attrs);
 return '<img'+attrs+' decoding="async" loading="'+(hero?'eager':'lazy')+'" fetchpriority="'+(hero?'high':'low')+'">';
});
await writeFile(path.join(out,'index.html'),html);
await writeFile(path.join(out,'asset-manifest.json'),JSON.stringify(manifest,null,2)+'\n');
console.log(`Built static site: ${Object.keys(manifest).length} assets, ${Buffer.byteLength(html)} B HTML, ${Buffer.byteLength(app)} B JavaScript.`);
