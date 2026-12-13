'use strict';
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const source=fs.readFileSync(path.join(root,'js/m1-lesson9-illustrations.js'),'utf8');
new vm.Script(source);
assert.match(source,/m1-who-gal/);
assert.match(source,/if\(!lesson\|\|lesson\.dataset\.illustrated\)return/);
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const lesson=html.match(/<section class="lesson" data-title="Who gets missed"[\s\S]*?<\/section>/)[0];
assert.match(lesson,/id="m1-recognition-lesson"/);
assert.match(lesson,/m1-who-gal/);
assert.match(lesson,/m1-who-1-girls/);
assert.match(lesson,/m1-who-2-early/);
assert.match(lesson,/m1-who-3-neuro/);
assert.match(lesson,/m1-who-4-overshadow/);
assert.match(lesson,/m1-who-5-justice/);
assert.equal((lesson.match(/<li><strong>/g)||[]).length,15,'Eleven contexts and four deep-dive entries retained');
assert.match(lesson,/do not run universal screening/);
assert.match(lesson,/Girls and women/);
assert.match(lesson,/Deep dive: debates/);
const stems=['m1-who-1-girls','m1-who-2-early','m1-who-3-neuro','m1-who-4-overshadow','m1-who-5-justice'];
for(const stem of stems){
 const png=path.join(root,'images',`${stem}-anime6b-x4.png`);
 assert.ok(fs.existsSync(png),png);
}
console.log('Lesson 9: five who-gets-missed gallery boards, contexts, deep dive and JS guard verified.');
