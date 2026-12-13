/* Visual recognition teaching for Module 1 lesson 9. Original groups are retained. */
(function(){
'use strict';
var topics=[
 {key:'girls-women',tab:'Girls and women',title:'Girls and women: look beyond the visible behaviour',file:'m1-depth-lesson9-girls-women.png',groups:[],alt:'A quiet girl loses a classroom instruction, an adult woman uses reminders and extra time to keep up, and a clinician explores childhood, different settings and daily impact. Less visible difficulties can still matter; presentations are not determined by gender.',steps:[
  ['Notice more than activity','A person may sit quietly while losing the thread or leaving work unfinished. A calm appearance is not a measure of the effort or difficulty involved.'],
  ['Ask what keeping up requires','Explore extra time, repeated reminders and help from others. These may explain why an apparently successful person still reports significant difficulties.'],
  ['Check the pattern, not a stereotype','Ask for examples over time and in different settings. Girls and women can have any presentation; these examples do not define what ADHD must look like.']
 ]},
 {key:'early-history',tab:'Early and family history',title:'Early and family history: reasons to look more closely',file:'m1-depth-lesson9-early-history.png',groups:[0,1,4],alt:'Three separate contexts show neonatal care after preterm birth, a looked-after child reviewing history with a carer, and relatives describing similar difficulties. These contexts prompt greater awareness; they are not a causal chain or proof of ADHD.',steps:[
  ['Use the developmental history','Birth and early-development information can help establish the wider picture. A risk context alone does not tell you whether current attention or activity symptoms meet ADHD criteria.'],
  ['Build a history without blame','For a looked-after child, earlier records and accounts may be incomplete or spread between people. Include the child and current carers, and explore other explanations for difficulties.'],
  ['Assess relatives individually','A diagnosed close relative is relevant information, not a diagnosis for the person in front of you. Similar experiences can be worth exploring without assuming their cause.']
 ]},
 {key:'neuro-health',tab:'Neurodevelopment and health',title:'Neurodevelopment and health: avoid one-label explanations',file:'m1-depth-lesson9-neuro-health.png',groups:[5,6,10],alt:'Independent examples show neurodevelopmental conditions, epilepsy, and acquired brain injury considered alongside attention difficulties. An injury timeline separates childhood experiences from later changes. One diagnosis should not automatically explain every symptom.',steps:[
  ['Consider coexistence and overlap','Autism, tics, intellectual disability and specific learning difficulties do not all mean the same thing. Ask which difficulties are present and compare with the person’s developmental abilities.'],
  ['Clarify timing and context','With epilepsy or another health condition, explore when difficulties occur and what else may contribute. A history of episodes and a history of everyday functioning answer different questions.'],
  ['Distinguish new from long-standing changes','After brain injury, establish the timeline before and after the injury. New attention difficulties should not automatically be labelled as long-standing childhood ADHD.']
 ]},
 {key:'other-diagnoses',tab:'Other diagnoses',title:'When another diagnosis draws all the attention',file:'m1-depth-lesson9-other-diagnoses.png',groups:[2,3,7],alt:'Three consultations show a child with behavioural difficulties, a young person with anxiety or low mood, and an adult in mental health care. Each has their attention and activity history explored separately rather than assumed to be fully explained by an existing diagnosis.',steps:[
  ['Look beyond the first description','ODD means oppositional defiant disorder. Behaviour described as oppositional may have more than one explanation. Explore understanding, attention, emotions and circumstances rather than inferring intent.'],
  ['Do not turn overlap into a shortcut','Anxiety, depression and ADHD can share some difficulties and can coexist. Explore the course of symptoms instead of assuming that an existing diagnosis rules ADHD in or out.'],
  ['Review the whole history','Current mental health needs remain important. Considering ADHD adds a developmental question; it does not erase another condition or explain every symptom.']
 ]},
 {key:'care-settings',tab:'Care and justice settings',title:'Recognition in care and justice settings',file:'m1-depth-lesson9-care-settings.png',groups:[8,9],alt:'A clinician asks about current and past substance use, an adviser makes an appointment plan understandable, and an assessment reviews developmental history, symptoms, settings and impact. Recognition is targeted to a concern, not an automatic diagnosis or blanket school screening.',steps:[
  ['Ask openly about both sets of needs','Substance-use history is relevant, but the pattern of attention difficulties still needs exploration. Avoid assuming that every difficulty is either ADHD or substance-related.'],
  ['Remove barriers to being understood','In justice settings, clear instructions and checking understanding help reveal what the person is experiencing. Justice-system contact does not establish ADHD or define the person.'],
  ['Follow up a concern appropriately','Greater awareness means exploring relevant concerns and arranging suitable assessment. It does not mean automatically diagnosing everyone in a listed group or screening every pupil.']
 ]}
];
function el(tag,cls,text){var n=document.createElement(tag);if(cls)n.className=cls;if(text)n.textContent=text;return n;}
function figure(item){
 var f=el('figure','m1-l9-figure m1-illustrated');f.dataset.title=item.title;
 var b=el('button','ag-zoom-trigger');b.type='button';b.setAttribute('aria-label','Enlarge illustration: '+item.title);b.setAttribute('aria-haspopup','dialog');
 var pic=el('picture'),img=el('img');img.src='images/'+item.file;img.alt=item.alt;img.width=1024;img.height=1536;img.loading='lazy';img.decoding='async';pic.appendChild(img);b.appendChild(pic);
 var hint=el('span','ag-zoom-hint','⤢ Enlarge illustration');hint.setAttribute('aria-hidden','true');b.appendChild(hint);f.appendChild(b);return f;
}
function start(){
 var lesson=document.querySelector('#m1 .lesson[data-title="Who gets missed"]');if(!lesson||lesson.dataset.illustrated)return;
 // Gallery boards (m1-who-gal) replace the old explorer — leave the lesson alone
 if(lesson.querySelector('.m1-who-gal,.gst-gal'))return;
 var grid=lesson.querySelector('.risk-grid'),groups=grid&&Array.from(grid.children);if(!groups||groups.length!==11)return;
 lesson.dataset.illustrated='true';lesson.classList.add('m1-l9');
 var women=Array.from(lesson.querySelectorAll(':scope > p')).find(function(p){return p.querySelector('strong')&&p.querySelector('strong').textContent==='Girls and women';});
 var root=el('div','m1-l9-explorer'),nav=el('div','m1-l9-tabs');nav.setAttribute('role','tablist');nav.setAttribute('aria-label','Explore who may be missed');root.appendChild(nav);grid.before(root);
 var panels=[],buttons=[];
 topics.forEach(function(item,i){
  var b=el('button','m1-l9-tab',item.tab);b.type='button';b.id='m1-l9-tab-'+item.key;b.setAttribute('role','tab');b.setAttribute('aria-controls','m1-l9-panel-'+item.key);nav.appendChild(b);buttons.push(b);
  var panel=el('div','m1-l9-panel');panel.id='m1-l9-panel-'+item.key;panel.setAttribute('role','tabpanel');panel.setAttribute('aria-labelledby',b.id);panel.appendChild(figure(item));
  if(i===0&&women){var text=el('div','m1-l9-context');text.appendChild(women);panel.appendChild(text);}
  if(item.groups.length){var context=el('div','m1-l9-context');context.appendChild(el('h3','','Contexts to keep in mind'));var list=el('ul','risk-grid');item.groups.forEach(function(index){list.appendChild(groups[index]);});context.appendChild(list);panel.appendChild(context);}
  root.appendChild(panel);panels.push(panel);b.addEventListener('click',function(){select(i);});
 });
 grid.remove();
 function select(index){panels.forEach(function(p,i){p.hidden=i!==index;buttons[i].tabIndex=i===index?0:-1;buttons[i].setAttribute('aria-selected',String(i===index));});}
 nav.addEventListener('keydown',function(e){var i=buttons.indexOf(e.target);if(i<0)return;var next=i;if(e.key==='ArrowRight'||e.key==='ArrowDown')next=(i+1)%buttons.length;else if(e.key==='ArrowLeft'||e.key==='ArrowUp')next=(i+buttons.length-1)%buttons.length;else if(e.key==='Home')next=0;else if(e.key==='End')next=buttons.length-1;else return;e.preventDefault();select(next);buttons[next].focus();});
 select(0);
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
