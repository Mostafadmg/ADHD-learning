/* Lesson 8: explanatory artwork alongside the original, readable teaching text. */
(function(){
'use strict';
var statistics=[
 {key:'commonness',tab:'How common?',title:'How common is ADHD?',file:'m1-depth-lesson8-commonness.png',alt:'Illustrated school, adult-life and recognition examples explain approximately 5–6 in 100 children and young people, 2.5–3 in 100 adults, and the higher rate of childhood diagnosis in boys. Quieter difficulties in girls and women can be missed.',steps:[
  ['Read the denominator','5–6% means about five or six in every 100 children and young people in a studied population. It does not mean that five or six children in every classroom must have ADHD.'],
  ['Compare the right groups','Adult estimates describe a different age group. Some childhood symptoms change or lessen, while other people continue to have significant difficulties.'],
  ['Separate recognition from presentation','Visible activity may attract attention sooner than quiet disorganisation. Ask girls, boys and adults about the full pattern rather than using sex or outward behaviour as a shortcut.']
 ]},
 {key:'heritability',tab:'Families and genes',title:'What does heritability mean?',file:'m1-depth-lesson8-heritability.png',alt:'A family shares traits, many genetic influences interact with development and environment, and a clinician assesses one person. About 74% heritability describes variation in liability across a population, not the proportion of one person’s ADHD caused by genes or a child’s inheritance probability.',steps:[
  ['Family patterns are relevant','Similar difficulties in a parent or sibling can be a useful part of the history. Relatives need their own assessment; shared traits do not establish a diagnosis.'],
  ['Understand the percentage','Heritability estimates how much variation in susceptibility between people is associated with genetic differences in the population studied. It is not a percentage of an individual’s symptoms.'],
  ['Many influences combine','There is no single gene that explains most ADHD. Development and environment also matter. Family support can improve daily functioning without making the family the cause of ADHD; a family history does not replace clinical assessment.']
 ]},
 {key:'persistence-risk',tab:'Persistence and risk',title:'Persistence and risk: two different questions',file:'m1-depth-lesson8-persistence-risk.png',alt:'Two distinct study questions are illustrated. An older follow-up estimate found about 65% of childhood ADHD cases had residual or full ADHD with impairment at 25, including about 15% meeting full criteria. A separate cohort comparison found roughly twice the mortality rate. Neither estimate predicts one person’s future.',steps:[
  ['Define what continues','The 65% estimate includes residual symptoms with impairment as well as full ADHD. The roughly 15% meeting full criteria is part of that group, not an additional 15%. These are older follow-up estimates, not a fixed course for everyone.'],
  ['Distinguish rate from probability','About 2× compares mortality rates between study groups. It is not a 2% chance of dying, does not specify a person’s absolute risk, and does not mean their lifespan is halved.'],
  ['Bring the numbers back to the person','Continuing impairment and avoidable hazards deserve review. Ask about current functioning, accidents and safety rather than assuming what will happen from a group average.']
 ]}
];
var impacts=[
 {key:'education',file:'m1-depth-lesson8-education.png',title:'Education',alt:'A girl understands a classroom topic but loses a multi-step instruction, leaves work unfinished and misses a deadline. A teacher makes the steps visible and checks back. Ability is distinguished from the practical skills needed to demonstrate learning.',steps:[
  ['Skill is not the same as performance','A child may understand the subject but lose their place, miss an instruction or forget to hand work in. The difficulty can be completing and showing the learning, not grasping it.'],
  ['Follow the chain of consequences','Repeated unfinished work can affect marks, participation and confidence. Ask about the effort and adult prompting behind apparently satisfactory results.'],
  ['Match support to the obstacle','Clear instructions, smaller task steps and suitable adjustments can make demands easier to manage. Assess learning difficulties separately and review the wider care plan.']
 ]},
 {key:'work-money',file:'m1-depth-lesson8-work-money.png',title:'Work and money',alt:'Competing messages and tasks interrupt an adult’s report. An unfinished deadline and a late bill illustrate consequences. She then agrees priorities with a colleague and uses a calendar and bill reminder.',steps:[
  ['Notice the hidden task demands','Starting, prioritising, remembering and restarting are separate demands. Someone can know how to do a job yet struggle to keep several responsibilities on track.'],
  ['Ask about practical costs','A missed deadline or unopened bill can lead to repeated difficulties at work or extra charges. Find out what actually happens rather than inferring it from symptoms alone.'],
  ['Make the next action external','A visible priority list, agreed check-ins and reminders reduce what has to be held in mind. Choose supports with the person and check whether they improve the relevant task.']
 ]},
 {key:'injuries-driving',file:'m1-depth-lesson8-injuries-driving.png',title:'Injuries and driving',alt:'A driver prepares to leave a parked car, attention cues highlight a pedestrian crossing, and a clinician reviews safety with her. Putting the phone away before departure and fastening the seatbelt illustrate practical precautions; no collision is shown.',steps:[
  ['Connect symptoms to the task','Driving requires sustained attention, noticing changing cues and pausing before acting. Ask whether the person’s actual symptoms interfere with those demands.'],
  ['Assess safety directly','Explore accidents, near misses and other relevant factors, including sleep and substance use. A population association cannot determine whether one individual can drive safely.'],
  ['Review a practical plan','Discuss reducing distractions, current symptoms and treatment with the appropriate clinician. Medication use alone is not evidence that someone is safe to drive.']
 ]},
 {key:'substance-use',file:'m1-depth-lesson8-substance-use.png',title:'Substance use',alt:'An adult considers stress and sleep, has an open conversation about nicotine, alcohol and other substances, and agrees coordinated ADHD and substance-use care. The image distinguishes prescribed ADHD treatment from substance misuse.',steps:[
  ['Understand the person’s pattern','Ask what is used, how often, in what circumstances and with what effects. People may describe trying to cope; that does not establish that a substance is effective or safe.'],
  ['Keep the conversation open','Use neutral questions and explore risks without blame. Substance-use difficulties and ADHD can coexist and each needs appropriate assessment.'],
  ['Coordinate rather than substitute','ADHD care does not replace treatment for a substance-use disorder. Agree follow-up and relevant support, with careful review of prescribed treatment and misuse risks.']
 ]},
 {key:'justice',file:'m1-depth-lesson8-justice.png',title:'Justice system',alt:'A clinician explores an adult’s individual difficulties, an adviser clarifies an appointment letter, and practical reminders and coordinated care are agreed. No crime is depicted: ADHD does not determine criminal behaviour.',steps:[
  ['Avoid a stereotype','ADHD does not mean that someone will offend. If a person is involved with the justice system, explore their own circumstances and coexisting needs.'],
  ['Look for communication barriers','Difficulty following several instructions, remembering an appointment or pausing before acting may complicate an existing situation. Clarify what the person understands.'],
  ['Make requirements manageable','Plain language, written steps, reminders and coordination with relevant professionals can help the person engage with care and requirements. A diagnosis does not explain every behaviour.']
 ]},
 {key:'relationships',file:'m1-depth-lesson8-relationships.png',title:'Relationships and mental health',alt:'An adult misses part of a conversation and forgets an agreed task; both partners feel misunderstood. They discuss the recurring pattern with a clinician, use shared reminders and consider mood and anxiety separately.',steps:[
  ['Separate intention from what happens','Losing part of a conversation or forgetting an agreement may be experienced as not caring. Ask both about the action and its effect rather than assuming an intention.'],
  ['Explore the emotional impact','Repeated misunderstandings can affect confidence and relationships. Anxiety or depression may coexist and should not automatically be attributed to ADHD.'],
  ['Build shared understanding','Explaining the pattern, agreeing reminders and practising communication can support daily life. Include the person’s preferences and assess other mental health needs in their own right.']
 ]}
];
function el(tag,cls,text){var node=document.createElement(tag);if(cls)node.className=cls;if(text)node.textContent=text;return node;}
function figure(item){
 var f=el('figure','m1-l8-figure m1-illustrated');f.dataset.title=item.title;
 var button=el('button','ag-zoom-trigger');button.type='button';button.setAttribute('aria-label','Enlarge illustration: '+item.title);button.setAttribute('aria-haspopup','dialog');
 var picture=el('picture'),img=el('img');img.src='images/'+item.file;img.alt=item.alt;var detailed=item.file.indexOf('m1-depth-')===0;img.width=detailed?1024:1536;img.height=detailed?1536:1024;img.loading='lazy';img.decoding='async';picture.appendChild(img);button.appendChild(picture);
 var hint=el('span','ag-zoom-hint','⤢ Enlarge illustration');hint.setAttribute('aria-hidden','true');button.appendChild(hint);f.appendChild(button);return f;
}
function tabs(root,panels,items,prefix,label){
 var nav=el('div','m1-l8-tabs');nav.setAttribute('role','tablist');nav.setAttribute('aria-label',label);
 var buttons=items.map(function(item,i){var b=el('button','m1-l8-tab',item.tab||item.title);b.type='button';b.id=prefix+'-tab-'+item.key;b.setAttribute('role','tab');b.setAttribute('aria-controls',prefix+'-panel-'+item.key);b.addEventListener('click',function(){select(i);});nav.appendChild(b);return b;});
 panels.forEach(function(p,i){p.id=prefix+'-panel-'+items[i].key;p.setAttribute('role','tabpanel');p.setAttribute('aria-labelledby',buttons[i].id);});
 function select(index){panels.forEach(function(p,i){p.hidden=i!==index;buttons[i].tabIndex=i===index?0:-1;buttons[i].setAttribute('aria-selected',String(i===index));});}
 nav.addEventListener('keydown',function(e){var i=buttons.indexOf(e.target);if(i<0)return;var n=i;if(e.key==='ArrowRight'||e.key==='ArrowDown')n=(i+1)%buttons.length;else if(e.key==='ArrowLeft'||e.key==='ArrowUp')n=(i+buttons.length-1)%buttons.length;else if(e.key==='Home')n=0;else if(e.key==='End')n=buttons.length-1;else return;e.preventDefault();select(n);buttons[n].focus();});
 root.insertBefore(nav,root.firstChild);select(0);
}
function start(){
 var lesson=document.querySelector('#m1 .lesson[data-title="How common it is and why it matters"]');if(!lesson||lesson.dataset.illustrated)return;
 if(lesson.querySelector('.m1-prevalence-gal,.gst-gal'))return;
 lesson.dataset.illustrated='true';lesson.classList.add('m1-l8');
 var statGrid=lesson.querySelector('.stat-grid'),numberRoot=el('div','m1-l8-explorer m1-l8-numbers');
 var h=el('h3','','Understand the numbers, step by step'),intro=el('p','m1-l8-intro','Choose a question to see what the numbers describe, how to interpret them and what they mean in practice.');
 statGrid.after(h,intro,numberRoot);
 var numberPanels=statistics.map(function(item){var panel=el('div','m1-l8-panel');panel.appendChild(figure(item));numberRoot.appendChild(panel);return panel;});
 tabs(numberRoot,numberPanels,statistics,'m1-l8-number','Explore ADHD statistics');
 var grid=lesson.querySelector('.cost-grid'),articles=Array.from(grid.querySelectorAll(':scope > article.cost'));if(articles.length!==impacts.length)return;
 grid.classList.add('m1-l8-explorer','m1-l8-impacts');
 articles.forEach(function(article,i){var data=impacts[i],header=article.querySelector('.cost-h');header.after(figure(data));});
 tabs(grid,articles,impacts,'m1-l8-impact','Explore six areas of everyday life');
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
