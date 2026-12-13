/* Module 1 lesson 7: switch between the original explanation and a drawn explainer. */
(function(){
'use strict';
var TOPICS = [
  {
    "key": "executive-function",
    "title": "Executive function",
    "file": "m1-feature-clinical-executive-function.png",
    "alt": "Five-step clinical guide to writing and sending a work report: plan and prioritise, start, hold the next step in working memory, monitor time and progress, then finish and switch. Each step illustrates a bottleneck, a practical support and a clinical question. Assess the lifelong pattern, impact and alternative explanations."
  },
  {
    "key": "emotional-regulation",
    "title": "Emotional dysregulation",
    "subtitle": "Intensity, reactions and recovery",
    "file": "m1-feature-clinical-emotional-regulation.png",
    "alt": "Five-step clinical guide to a strong reaction to feedback: distinguish the event from its interpretation, notice feelings and body signals, separate urge from action, explore impact and recovery, then review the pattern. Supports include pausing before replying and agreeing a response to practise. Explore sleep, mood, anxiety and other explanations; intense feelings are not specific to ADHD."
  },
  {
    "key": "time-awareness",
    "title": "Time blindness",
    "subtitle": "Estimating and managing time",
    "file": "m1-feature-clinical-time-awareness.png",
    "alt": "Five-step clinical guide to reaching an appointment: compare estimated and actual task time, include preparation and travel, plan backwards, make passing time visible, and review the plan. For a 10:00 appointment, leaving at 09:20 allows 30 minutes of travel and a 10-minute buffer. Time blindness is an informal term, not a diagnostic criterion."
  },
  {
    "key": "hyperfocus",
    "title": "Hyperfocus",
    "file": "m1-feature-clinical-hyperfocus.png",
    "alt": "Five-step clinical guide to absorption in a creative project: identify what engages attention, notice missed cues, weigh progress against missed needs, plan a stopping point, and bridge to the next task. Save work, leave a return note and make the next action visible. Hyperfocus is not a diagnostic criterion; intense focus neither proves nor rules out ADHD."
  },
  {
    "key": "sleep",
    "title": "Sleep problems",
    "file": "m1-feature-clinical-sleep.png",
    "alt": "Five-step clinical guide to sleep: map evening activities, distinguish time in bed from sleep, connect disrupted sleep with daytime attention and mood, record the pattern in a diary, and check other causes such as breathing pauses, restless legs, mood and medicines. Sleep problems may mimic or coexist with ADHD; review persistent problems with a clinician."
  },
  {
    "key": "strengths",
    "title": "Strengths",
    "subtitle": "Individual abilities and support",
    "file": "m1-feature-clinical-strengths.png",
    "alt": "Five-step strengths-based clinical guide: find a concrete example of something done well, identify the conditions that helped, keep difficulties visible, match the role with support, then choose and review a shared goal. Good ideas and impaired follow-through may coexist. There is no universal ADHD strength or superpower; ask about the individual's abilities and support needs."
  }
];
function init(){
 var lesson=document.querySelector('#m1 .lesson[data-title="Beyond the 18 symptoms"]');
 var box=lesson&&lesson.querySelector('.fx[data-practice]');
 if(!box||box.dataset.illustrationsReady)return;
 var panels=Array.from(box.querySelectorAll('.pr-panel')).filter(function(p){return p.closest('[data-practice]')===box;});
 if(panels.length!==TOPICS.length)return;
 box.dataset.illustrationsReady='true';
 box.classList.add('fx-illustrated');
 box.id='m1-feature-explorer';
 var tabs=box.querySelectorAll('.fx-tabs .fx-tab');
 TOPICS.forEach(function(topic,i){
  var subtitle=tabs[i]&&tabs[i].querySelector('.fx-tt small');
  if(subtitle&&topic.subtitle)subtitle.textContent=topic.subtitle;
 });
 var stage=document.createElement('div');stage.className='fx-stage';
 var toolbar=document.createElement('div');toolbar.className='fx-view-toolbar';
 var label=document.createElement('span');label.className='fx-view-label';label.textContent='Explore this topic';
 var choices=document.createElement('div');choices.className='fx-view-choices';
 choices.setAttribute('role','group');choices.setAttribute('aria-label','Topic view');
 var controls={};
 ['explanation','illustration'].forEach(function(mode){
  var b=document.createElement('button');b.type='button';b.className='fx-view-button';
  b.textContent=mode==='explanation'?'Explanation':'Illustration';
  b.dataset.view=mode;b.setAttribute('aria-pressed',mode==='explanation'?'true':'false');
  choices.appendChild(b);controls[mode]=b;
 });
 toolbar.append(label,choices);stage.appendChild(toolbar);
 var views=[];
 panels.forEach(function(panel,i){
  var topic=TOPICS[i],heading=panel.querySelector('.fx-h');
  var explanation=document.createElement('div');explanation.className='fx-explanation';
  Array.from(panel.childNodes).forEach(function(node){if(node!==heading)explanation.appendChild(node);});
  var visual=document.createElement('div');visual.className='fx-visual';visual.hidden=true;
  var figure=document.createElement('figure');figure.className='m1-illustrated fx-illustration fx-clinical';
  figure.dataset.title=topic.title+' · Illustrated guide';
  var button=document.createElement('button');button.type='button';button.className='ag-zoom-trigger';
  button.setAttribute('aria-label','Enlarge illustration: '+topic.title);button.setAttribute('aria-haspopup','dialog');
  var picture=document.createElement('picture'),img=document.createElement('img');
  img.src='images/'+topic.file;img.alt=topic.alt;
  img.width=1024;img.height=1536;img.loading='lazy';img.decoding='async';
  picture.appendChild(img);
  button.appendChild(picture);figure.appendChild(button);visual.appendChild(figure);
  var error=document.createElement('p');error.className='fx-image-error';error.hidden=true;
  error.textContent='This illustration could not load. Choose Explanation to continue reading.';
  img.addEventListener('error',function(){error.hidden=false;});
  img.addEventListener('load',function(){error.hidden=true;});
  visual.appendChild(error);panel.append(explanation,visual);stage.appendChild(panel);
  views.push({explanation:explanation,visual:visual});
 });
 box.appendChild(stage);
 var panelIds=panels.map(function(p){return p.id;}).filter(Boolean).join(' ');
 Object.keys(controls).forEach(function(mode){
  if(panelIds)controls[mode].setAttribute('aria-controls',panelIds);
  controls[mode].addEventListener('click',function(){
   Object.keys(controls).forEach(function(key){controls[key].setAttribute('aria-pressed',key===mode?'true':'false');});
   views.forEach(function(v){v.explanation.hidden=mode!=='explanation';v.visual.hidden=mode!=='illustration';});
   box.dataset.view=mode;
  });
 });
 box.dataset.view='explanation';
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
