'use strict';
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const vm=require('node:vm');
const read=file=>fs.readFileSync(path.join(__dirname,'..',file),'utf8');
const html=read('index.html'),app=read('js/app.js');
new vm.Script(app);
for(const gal of ['m1-what-gal','m1-rules-gal','m1-recording-gal','m1-beyond-gal','m1-who-gal','m1-stigma-gal']){
 assert.match(html,new RegExp(gal),'Gallery present: '+gal);
}
assert.match(html,/m1-stigma-1-cycle/);
assert.match(html,/m1-beyond-1-attention/);
assert.match(html,/m1-who-1-girls/);
assert.match(app,/f\.closest\('#m1'\) && f\.dataset\.imageSteps/,'Image-only behaviour scoped to Module 1');
assert.match(app,/sel\(stepKeys\[0\]\)/);
const l9=read('js/m1-lesson9-illustrations.js');
new vm.Script(l9);
assert.match(l9,/m1-who-gal/);
assert.match(html,/<ol class="walk">/,'Other modules retain their walkthrough explanations');
console.log('Module 1 galleries: what/rules/recording/beyond/who/stigma present; JS guards retained.');
