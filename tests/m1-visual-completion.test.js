'use strict';
const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const vm=require('node:vm');
const root=path.resolve(__dirname,'..');
const app=fs.readFileSync(path.join(root,'js/app.js'),'utf8');
new vm.Script(app);
const files=[
 'm1-depth-child-pattern.png',
 'm1-depth-child-development.png',
 'm1-depth-child-settings.png',
 'm1-depth-child-impact.png',
 'm1-depth-child-support.png',
 'm1-depth-domain-inattention.png',
 'm1-depth-domain-hyperactivity.png',
 'm1-depth-domain-impulsivity.png',
 'm1-depth-presentations.png',
 'm1-depth-domain-goals.png',
 'm1-depth-life-course.png'
];
files.forEach(file=>{
 const png=fs.readFileSync(path.join(root,'images',file));
 assert.equal(png.subarray(0,8).toString('hex'),'89504e470d0a1a0a',file);
 assert.equal(png.readUInt32BE(16),1024,file+' width');
 assert.equal(png.readUInt32BE(20),1536,file+' height');
 if(!file.includes('life-course'))assert.ok(app.includes('images/'+file),file+' is mapped to a walkthrough');
});
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
assert.match(html,/id="m1-child-walkthrough"/);
assert.match(html,/id="m1-life-course-illustrated"/);
const m1=html.slice(html.indexOf('id="m1"'),html.indexOf('id="m2"'));
assert.ok(m1.includes('images/adhd-attention-regulation-reference.png'),'Approved poster retained');
assert.ok(m1.includes('images/m1-depth-stigma.png'),'Existing explanatory stigma sequence retained');
console.log('Module 1 visual completion verified: eleven mapped/reused PNGs, dimensions, anchors and retained approved posters.');
