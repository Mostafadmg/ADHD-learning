'use strict';
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const visuals=fs.readFileSync(path.join(root,'css/assess-visuals.css'),'utf8');
const posters=fs.readFileSync(path.join(root,'css/course-posters.css'),'utf8');
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const modal=fs.readFileSync(path.join(root,'js/assess-image-modal.js'),'utf8');
assert.match(visuals,/\.ag-zoom-hint\{display:none!important\}/);
assert.match(posters,/\.course-poster-enlarge\{display:none!important\}/);
assert.match(modal,/ev.target.closest\('\.ag-zoom-trigger'\)/);
assert.match(modal,/aria-haspopup/);
assert.match(modal,/aria-label/);
assert.match(modal,/dialog.showModal\(\)/);
const presentations=html.match(/<figure[^>]*id="m1-recording-1"[\s\S]*?<\/figure>/)[0];
assert.match(presentations,/<button[^>]*class="ag-zoom-trigger"[^>]*aria-label=/);
assert.match(presentations,/<picture>[\s\S]*?<img/);
assert.match(html,/css\/assess-visuals.css\?v=20261109-pointer/);
assert.match(html,/css\/course-posters.css\?v=20261109-pointer/);
for(const file of ['css/assess-visuals.css','css/course-posters.css','css/styles.css','css/m4-diet.css']){
 const css=fs.readFileSync(path.join(root,file),'utf8');
 assert.doesNotMatch(css,/cursor:\s*zoom-(in|out)/,file+' uses pointer cursors instead of magnifiers');
}
assert.match(visuals,/\.ag-zoom-trigger\{[^}]*cursor:pointer/);
assert.match(posters,/\.course-poster-open\{[^}]*cursor:pointer/);
console.log('Visible enlarge strips hidden; accessible image buttons and shared modal behaviour retained.');
