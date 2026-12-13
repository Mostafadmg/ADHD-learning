'use strict';
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const lesson=html.match(/<section class="lesson" id="m1-stigma"[\s\S]*?<\/section>/)[0];
assert.match(lesson,/m1-stigma-gal/);
assert.match(lesson,/m1-stigma-1-cycle/);
assert.match(lesson,/m1-stigma-2-forms/);
assert.match(lesson,/m1-stigma-3-clinic/);
assert.match(lesson,/Go deeper/);
assert.match(lesson,/#m2-models/);
assert.match(lesson,/#sp/);
assert.match(lesson,/#m9/);
for(const stem of ['m1-stigma-1-cycle','m1-stigma-2-forms','m1-stigma-3-clinic']){
 assert.ok(fs.existsSync(path.join(__dirname,'../images',`${stem}-anime6b-x4.png`)),stem);
}
assert.match(html,/css\/styles\.css\?v=/);
console.log('Stigma lesson: three gallery boards with 4K masters and deeper links retained.');
