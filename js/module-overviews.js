/* Course introductions: enhance the existing overview without replacing lesson navigation or saved progress. */
(function(){
  'use strict';
  var CONTENT = {
    m1: {theme:'foundation', image:'images/overview-foundations.png', alt:'An illustrated child in a classroom and an adult at a study desk, showing everyday life at different ages.', lead:'Start with the person. Learn the language, recognise the pattern and understand the rules behind an ADHD diagnosis.', lens:'What makes a pattern more than an isolated moment?', skills:[['Recognise the pattern','Explore the symptoms through child and adult examples.'],['Understand the rules','Connect symptoms with onset, duration, settings and impairment.'],['See the whole person','Explore lived experience, missed presentations and the words we use.']]},
    m2: {theme:'foundation', lead:'Find out what causes ADHD, which brain networks work differently, the thinking models that turn the science into better questions, and how each medicine works.', lens:'How does the brain science change the questions you ask?', skills:[['Explore the science','Get to know brain networks, messengers and thinking models.'],['Follow the mechanism','Work through transporters, receptors and the main medicines.'],['Make it useful','Connect the science to practical clinical conversations.']]},
    m3: {theme:'assessment', image:'images/overview-assessment.png', alt:'An illustrated clinician and adult patient discussing assessment in a calm consulting room.', lead:'Follow the journey from a first concern to a well-prepared assessment. Learn what to gather, what to ask and what each tool adds.', lens:'What information would you want before the appointment?', skills:[['Recognise and refer','Follow the referral pathways for children and adults.'],['Prepare the evidence','Explore history, informants, rating scales and the pre-assessment pack.'],['Plan the next step','Work through the assessment process and pre-treatment checks.']]},
    ag: {theme:'assessment', image:'images/overview-assessment.png', alt:'An illustrated clinician and adult patient discussing assessment in a calm consulting room.', lead:'Take a guided tour of a full assessment. Practise asking useful questions, weighing evidence and explaining the outcome.', lens:'How would you turn a conversation into evidence?', skills:[['Ask with purpose','Practise accessible, open questions that draw out examples.'],['Build the picture','Work through 19 assessment steps and fictional cases.'],['Explain your reasoning','Practise formulation, reporting, feedback and audit.']]},
    dx: {theme:'assessment', lead:'Move from recognising a behaviour to judging the evidence. Compare the criteria and practise with everyday scenarios.', lens:'Does this example really meet the criterion?', skills:[['Compare the systems','Explore DSM-5-TR and ICD-11 side by side.'],['Test an example','Use the six questions and the scenario activities.'],['Record the judgement','Distinguish met, not met and insufficient evidence.']]},
    sim: {theme:'assessment', lead:'The evidence arrives one piece at a time. Work through staged cases and decide what you need to know next.', lens:'Would the next piece of evidence change your mind?', skills:[['Open the case','Read the referral, history and supporting information.'],['Weigh the evidence','Compare accounts, criteria and possible explanations.'],['Choose the next step','Practise a conclusion, or identify what is still missing.']]},
    sp: {theme:'assessment', lead:'Look beyond the familiar presentation. Explore how age, context and coexisting conditions change the questions you ask.', lens:'What might be easy to miss in this person?', skills:[['Notice what is hidden','Explore masking and less familiar presentations.'],['Adapt the conversation','Work through different life stages and developmental contexts.'],['Use the context','Consider the person’s setting, needs and assessment challenges.']]},
    m4: {theme:'treatment', lead:'Build a plan with the person. Work through support, shared decisions and the treatment pathways for different ages.', lens:'What comes next in this person’s treatment plan?', skills:[['Start with a shared plan','Explore goals, information and everyday support.'],['Follow the pathway','Compare the treatment sequences for different ages.'],['Apply it in practice','Try decisions about treatment trials, licences and adjustments.']]},
    m5: {theme:'treatment', lead:'Start with how each medicine works in the brain, then the products, release profiles, doses and the steps of titration.', lens:'How would you fit a medicine to someone’s day?', skills:[['Know the products','Explore medicines, formulations, brands and licences.'],['Plan a careful trial','Work through doses, titration and treatment response.'],['Handle the detail','Practise switching, stopping and controlled drug rules.']]},
    m6: {theme:'treatment', lead:'Keep care useful over time. Learn the rhythm of monitoring, the annual review and the responsibilities within shared care.', lens:'What needs checking at the next review?', skills:[['Know what to check','Work through the monitoring schedule and observations.'],['Respond to the findings','Consider benefit, adverse effects and adherence.'],['Keep care connected','Practise annual reviews, documentation and shared care.']]},
    m7: {theme:'safety', lead:'Work from a reported problem to a reasoned response. Explore adverse effects, interactions and situations that need extra thought.', lens:'What would make this problem more urgent?', skills:[['Assess the problem','Explore side effects, warning signs and urgency.'],['Check the medicine','Work through interactions and product-specific cautions.'],['Consider the situation','Practise advice for pregnancy, travel and other contexts.']]},
    m8: {theme:'safety', lead:'Keep more than one explanation in mind. Use the history to explore look-alikes, coexisting conditions and clinical priorities.', lens:'What else could explain the same complaint?', skills:[['Look for the clues','Explore onset, course, settings and possible mechanisms.'],['Compare explanations','Work through psychiatric, physical and developmental conditions.'],['Decide what to do next','Practise further enquiry, priorities and documentation.']]},
    m9: {theme:'practice', lead:'Bring the course into pharmacy practice. Connect patient conversations, medicine supply, professional scope and service governance.', lens:'What is your role in this patient’s care?', skills:[['Support the person','Practise clear counselling and escalation.'],['Manage supply','Explore controlled drugs, shortages and diversion concerns.'],['Develop your practice','Work through competence, protocols, supervision and audit.']]},
    m10: {theme:'practice', lead:'Put your learning into decisions. Explore branching cases where each choice brings a new piece of the problem into view.', lens:'Which option would you choose, and why?', skills:[['Understand the problem','Find the question behind a symptom or supply issue.'],['Make a decision','Apply the learning from products, monitoring and safety.'],['Learn from feedback','Review the reasoning and follow the case forward.']]},
    m11: {theme:'practice', image:'images/overview-handbook.png', alt:'An illustrated clinician’s reference desk with an open book, index cards and a desk lamp.', lead:'A practical companion for questions that arise in clinic. Find a topic, work through the decision and return to the detail when you need it.', lens:'Where would you look when a real question comes in?', skills:[['Find the detail','Look up products, formulations and licences.'],['Work the problem','Explore switching, missed doses, gaps and transitions.'],['Explain the plan','Practise counselling and the next steps in everyday situations.']]}
  };
  function el(tag, cls, text){var n=document.createElement(tag);if(cls)n.className=cls;if(text!==undefined)n.textContent=text;return n;}
  var views=[];
  document.querySelectorAll('main > .module').forEach(function(module){
    var config=CONTENT[module.id], head=module.querySelector(':scope > .mod-head'), box=module.querySelector('[data-lessons]');
    if(!config||!head||!box||head.dataset.overviewEnhanced)return;
    var title=head.querySelector('h1'), kicker=head.querySelector('.kicker'), meta=head.querySelector('.mod-meta');
    var lessons=Array.from(box.querySelectorAll(':scope > .lesson'));
    if(!title||!lessons.length||!box.querySelector('.ls-menu'))return;
    head.dataset.overviewEnhanced='true';head.classList.add('ov-course');head.dataset.theme=config.theme;
    var original=el('div','ov-original');while(head.firstChild)original.appendChild(head.firstChild);
    var hero=el('div','ov-hero'), copy=el('div','ov-copy');
    if(kicker)copy.appendChild(kicker);copy.appendChild(title);copy.appendChild(el('p','ov-lead',config.lead));
    var action=el('div','ov-action'), resume=el('button','btn ov-resume');resume.type='button';
    var arrow=el('span','ov-button-arrow','→');arrow.setAttribute('aria-hidden','true');
    var resumeText=el('span');resume.append(resumeText,arrow);
    var preview=el('button','ov-preview','Explore the lessons');preview.type='button';
    action.append(resume);copy.appendChild(action);
    var nextNote=el('p','ov-next-note');copy.appendChild(nextNote);
    var art=el('figure','ov-art'), cover=document.querySelector('.mcard[href="#'+module.id+'"] img');
    var image=el('img');image.src=config.image||(cover&&cover.getAttribute('src'))||'images/overview-assessment.png';
    image.alt=config.alt||'';image.width=1152;image.height=864;image.decoding='async';image.loading='lazy';
    var artLabel=el('figcaption','ov-art-caption');artLabel.append(el('span','ov-art-kicker','Your clinical lens'),el('span','ov-art-question',config.lens));
    art.append(image,artLabel);hero.append(copy,art);head.appendChild(hero);

    var minutes=lessons.reduce(function(sum,l){return sum+(+l.dataset.min||0);},0);
    var metaItems=meta?Array.from(meta.children):[];
    var activity=metaItems.find(function(n){return /practice questions|quiz questions/i.test(n.textContent);});
    var facts=el('div','ov-facts');facts.setAttribute('aria-label','Module at a glance');
    [[String(lessons.length),'lessons'],['~'+minutes+' min','learning time'],[activity?activity.textContent.trim().split(/\s*\+\s*/)[0]:'Learn and practise','activities and feedback']].forEach(function(f){var item=el('div','ov-fact');item.append(el('strong','',f[0]),el('span','',f[1]));facts.appendChild(item);});
    var progress=el('div','ov-progress'), progressLabel=el('span','ov-progress-label'), progressTrack=el('span','ov-progress-track'), progressFill=el('span');
    progressTrack.setAttribute('aria-hidden','true');progressTrack.appendChild(progressFill);progress.append(progressLabel,progressTrack);facts.appendChild(progress);head.appendChild(facts);

    /* Summary: the module's own learning outcomes (from its objectives box), shown as a short tick list. */
    var objBox=original.querySelector('.objectives'), outcomes=objBox?Array.from(objBox.querySelectorAll('li')).map(function(li){return li.textContent.replace(/\s+/g,' ').trim();}).filter(Boolean):[];
    if(outcomes.length){
      var learning=el('section','ov-learning');learning.setAttribute('aria-labelledby',module.id+'-ov-learning');
      var learningTitle=el('h2','ov-h','By the end you can');learningTitle.id=module.id+'-ov-learning';learning.appendChild(learningTitle);
      var ol=el('ul','ov-outcomes');outcomes.forEach(function(t){var li=el('li');var tick=el('span','ov-tick');tick.setAttribute('aria-hidden','true');tick.innerHTML='<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';li.append(tick,el('span','',t));ol.appendChild(li);});
      learning.appendChild(ol);head.appendChild(learning);
      var links=objBox.querySelector('.ag-links');objBox.remove();if(links)original.appendChild(links);
    }

    var plan=el('section','ov-plan');plan.setAttribute('aria-labelledby',module.id+'-ov-plan');
    var planHead=el('div','ov-plan-heading'), planText=el('div');
    var planTitle=el('h2','ov-h','The lessons');planTitle.id=module.id+'-ov-plan';planTitle.tabIndex=-1;planText.appendChild(planTitle);planHead.append(planText,el('span','ov-plan-note','Tap a lesson to open it'));plan.appendChild(planHead);
    var list=el('ol','ov-lesson-list'), lessonButtons=[];
    function openLesson(index){var button=box.querySelector('.ls-menu button[data-i="'+index+'"]');if(button)button.click();}
    lessons.forEach(function(lesson,i){var li=el('li'), button=el('button','ov-lesson');button.type='button';button.dataset.lessonIndex=String(i);
      var number=el('span','ov-lesson-number',String(i+1)), text=el('span','ov-lesson-title',lesson.dataset.title||'Lesson '+(i+1)), duration=el('span','ov-lesson-duration',(lesson.dataset.min||'')+' min'), status=el('span','ov-lesson-status');
      button.append(number,text,duration,status);button.addEventListener('click',function(){openLesson(i);});li.appendChild(button);list.appendChild(li);lessonButtons.push(button);
    });plan.appendChild(list); /* lesson list not shown: the sidebar and the lesson bar's menu already list every lesson */
    preview.addEventListener('click',function(){planTitle.focus({preventScroll:true});plan.scrollIntoView({behavior:window.matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth',block:'start'});});

    var details=el('details','ov-details'), summary=el('summary');summary.append(el('span','','Introduction, CPD and sources'),el('span','ov-details-plus','+'));details.append(summary,original);
    if(meta){
      /* Keep the original source/review/CPD information and make its first fact agree with the live lesson list. */
      if(metaItems[0]){metaItems[0].replaceChildren(el('strong','','~'+minutes+' min'),document.createTextNode(' in '+lessons.length+' lessons'));}
      meta.classList.add('ov-meta');original.insertBefore(meta,original.firstChild);
    }
    head.appendChild(details);
    // An empty original wrapper has no pedagogic value; retain all non-empty original content and its handlers.
    original.querySelectorAll(':scope > div').forEach(function(n){if(!n.textContent.trim()&&!n.children.length)n.remove();});
    var nextIndex=0;
    resume.addEventListener('click',function(){openLesson(nextIndex);});
    function sync(){
      var done=lessons.map(function(l,i){var b=box.querySelector('.ls-menu button[data-i="'+i+'"]');return !!b&&b.classList.contains('done');});
      var count=done.filter(Boolean).length;nextIndex=done.indexOf(false);if(nextIndex<0)nextIndex=0;
      resumeText.textContent=count===lessons.length?'Revisit this module':count?'Continue learning':'Start learning';
      resume.setAttribute('aria-label',resumeText.textContent+': lesson '+(nextIndex+1)+', '+(lessons[nextIndex].dataset.title||''));
      nextNote.textContent=(count===lessons.length?'Start again with lesson 1':count?'Up next · Lesson '+(nextIndex+1):'Begin with lesson 1')+' · '+lessons[nextIndex].dataset.title;
      progressLabel.textContent=count===lessons.length?'All lessons complete':count+' of '+lessons.length+' lessons complete';progressFill.style.width=Math.round(count/lessons.length*100)+'%';
      lessonButtons.forEach(function(button,i){button.classList.toggle('is-done',done[i]);button.classList.toggle('is-next',i===nextIndex&&count<lessons.length);var status=button.querySelector('.ov-lesson-status');status.textContent=done[i]?'Completed':i===nextIndex&&count?'Up next':'';button.setAttribute('aria-label','Lesson '+(i+1)+': '+lessons[i].dataset.title+', '+lessons[i].dataset.min+' minutes'+(done[i]?', completed':i===nextIndex&&count?', up next':''));});
      box.classList.toggle('ov-at-overview',!head.hidden);
    }
    sync();var pending=false;
    var observer=new MutationObserver(function(){if(pending)return;pending=true;queueMicrotask(function(){pending=false;sync();});});
    observer.observe(box.querySelector('.ls-menu'),{subtree:true,attributes:true,attributeFilter:['class']});
    observer.observe(head,{attributes:true,attributeFilter:['hidden']});
    views.push({module:module,sync:sync});
  });
  window.addEventListener('pageshow',function(){views.forEach(function(v){v.sync();});});
})();
