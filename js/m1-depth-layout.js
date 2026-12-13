/* Module 1: readable, full-width detailed teaching sheets, including step-changing images. */
(function(){
'use strict';
var ASSETS = {
  "m1-depth-lesson8-commonness.png": {
    "title": "How common is ADHD?",
    "width": 1024,
    "height": 1536,
    "alt": "How common is ADHD?. Prevalence is the proportion of a population who meet a defined set of criteria at a particular time. It is different from the proportion who have been recognised or diagnosed. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson8-heritability.png": {
    "title": "What does heritability mean?",
    "width": 1024,
    "height": 1536,
    "alt": "What does heritability mean?. Heritability describes how much variation in a trait or liability within a studied population is associated with genetic differences. It does not divide one person's ADHD into genetic and non-genetic pieces. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson8-persistence-risk.png": {
    "title": "Persistence and risk: two different questions",
    "width": 1024,
    "height": 1536,
    "alt": "Persistence and risk: two different questions. Persistence asks what happens to symptoms and impairment over time. A mortality rate ratio compares how often deaths occur in two study groups. These are different outcomes from different studies. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson8-education.png": {
    "title": "Education",
    "width": 1024,
    "height": 1536,
    "alt": "Education. Educational performance depends on more than understanding a subject. Attention, working memory, organisation and handing work in help a learner show what they know. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson8-work-money.png": {
    "title": "Work and money",
    "width": 1024,
    "height": 1536,
    "alt": "Work and money. Work and financial tasks require planning, starting, remembering and following through. Knowing how to do a task is different from managing several competing tasks reliably. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson8-injuries-driving.png": {
    "title": "Injuries and driving",
    "width": 1024,
    "height": 1536,
    "alt": "Injuries and driving. Driving and other safety-critical activities depend on noticing changing cues, sustaining attention and pausing before acting. Symptoms matter when they affect those real tasks. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson8-substance-use.png": {
    "title": "Substance use",
    "width": 1024,
    "height": 1536,
    "alt": "Substance use. ADHD and substance-use difficulties can coexist. Assessment needs to distinguish a lifelong pattern of attention and impulse-control difficulties from the effects of current use, withdrawal, poor sleep and other conditions. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson8-justice.png": {
    "title": "Justice system",
    "width": 1024,
    "height": 1536,
    "alt": "Justice system. Justice-system contact is a context in which ADHD may be under-recognised. It is not a symptom, a cause of ADHD or evidence that a person will offend. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson8-relationships.png": {
    "title": "Relationships and mental health",
    "width": 1024,
    "height": 1536,
    "alt": "Relationships and mental health. Repeated difficulties with attention, remembering agreements and impulse control can affect relationships. Intention, behaviour and the effect on another person are different parts of the conversation. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson9-girls-women.png": {
    "title": "Girls and women: look beyond the visible behaviour",
    "width": 1024,
    "height": 1536,
    "alt": "Girls and women: look beyond the visible behaviour. Under-recognition can occur when difficulties are less disruptive or are hidden by extra effort and support. Gender does not determine which ADHD presentation a person can have. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson9-early-history.png": {
    "title": "Early and family history: reasons to look more closely",
    "width": 1024,
    "height": 1536,
    "alt": "Early and family history: reasons to look more closely. Birth, care and family history can make clinicians more alert to ADHD, but these contexts do not establish the diagnosis. Each person's symptoms, development and functioning still need assessment. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson9-neuro-health.png": {
    "title": "Neurodevelopment and health: avoid one-label explanations",
    "width": 1024,
    "height": 1536,
    "alt": "Neurodevelopment and health: avoid one-label explanations. A neurodevelopmental or health diagnosis does not automatically explain every attention difficulty. Coexisting conditions, developmental expectations, episodes and new changes answer different clinical questions. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson9-other-diagnoses.png": {
    "title": "When another diagnosis draws all the attention",
    "width": 1024,
    "height": 1536,
    "alt": "When another diagnosis draws all the attention. Diagnostic overshadowing occurs when an existing label draws attention away from other needs. Considering ADHD means asking an additional developmental question, not dismissing another diagnosis. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-lesson9-care-settings.png": {
    "title": "Recognition in care and justice settings",
    "width": 1024,
    "height": 1536,
    "alt": "Recognition in care and justice settings. People in substance-use and justice services may have unrecognised ADHD or other unmet needs. Greater awareness means exploring a relevant concern, not automatically diagnosing everyone in a setting. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-child-pattern.png": {
    "title": "Childhood ADHD: a pattern, not one distracted moment",
    "width": 1024,
    "height": 1536,
    "alt": "Childhood ADHD: a pattern, not one distracted moment. ADHD involves a persistent pattern of inattention and/or hyperactivity-impulsivity that interferes with functioning or development. Ordinary occasional distraction is not the same as a repeated, developmentally inappropriate pattern. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-child-development.png": {
    "title": "Developmental expectations: compare fairly",
    "width": 1024,
    "height": 1536,
    "alt": "Developmental expectations: compare fairly. Developmental level describes the abilities and self-management reasonably expected for this child. The same behaviour can have a different meaning at different ages, with different learning needs and in different situations. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-child-settings.png": {
    "title": "Different settings: combine the evidence",
    "width": 1024,
    "height": 1536,
    "alt": "Different settings: combine the evidence. A setting is an important context in everyday life, such as home, school or activities with friends. ADHD assessment asks whether several symptoms occur in two or more settings, not whether every observer sees exactly the same behaviour. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-child-impact.png": {
    "title": "Impairment: connect symptoms with real consequences",
    "width": 1024,
    "height": 1536,
    "alt": "Impairment: connect symptoms with real consequences. Impairment means that difficulties interfere with everyday functioning or reduce its quality. It is different from simply having a trait or being inconvenient to an adult. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-child-support.png": {
    "title": "From concern to assessment and practical support",
    "width": 1024,
    "height": 1536,
    "alt": "From concern to assessment and practical support. A concern about attention or activity starts a conversation; it does not by itself establish a diagnosis. The next step is to understand the pattern, level of impairment and appropriate local assessment pathway. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-domain-inattention.png": {
    "title": "Inattention: understand the task difficulty",
    "width": 1024,
    "height": 1536,
    "alt": "Inattention: understand the task difficulty. Inattention is one of the two ADHD symptom domains. It includes persistent difficulties with attention, organisation and follow-through; it does not mean that a person can never concentrate or lacks intelligence. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-domain-hyperactivity.png": {
    "title": "Hyperactivity: movement, restlessness and context",
    "width": 1024,
    "height": 1536,
    "alt": "Hyperactivity: movement, restlessness and context. Hyperactivity-impulsivity is one ADHD symptom domain. Hyperactivity refers to activity or restlessness that is unusually frequent or marked for developmental level and context; it can look different across ages. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-domain-impulsivity.png": {
    "title": "Impulsivity: the gap between urge and action",
    "width": 1024,
    "height": 1536,
    "alt": "Impulsivity: the gap between urge and action. Impulsivity describes acting before pausing to consider the context or consequences. In ADHD, impulsivity symptoms sit within the hyperactivity-impulsivity domain; they are not a third separate symptom domain. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-domain-goals.png": {
    "title": "Treatment review: connect symptoms to meaningful goals",
    "width": 1024,
    "height": 1536,
    "alt": "Treatment review: connect symptoms to meaningful goals. An outcome goal describes a change that matters in everyday life. Symptom ratings and functioning provide related but different information; improving one does not automatically mean every problem has resolved. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-adult-emotions.png": {
    "title": "Adult emotional overwhelm: explore the pattern",
    "width": 1024,
    "height": 1536,
    "alt": "Adult emotional overwhelm: explore the pattern. Emotional dysregulation can accompany ADHD, but it is not one of the 18 core symptoms. Difficulty managing intense feelings can also arise with sleep problems, mood or anxiety conditions, trauma and other circumstances. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-adult-organisation.png": {
    "title": "Adult organisation: from intention to follow-through",
    "width": 1024,
    "height": 1536,
    "alt": "Adult organisation: from intention to follow-through. Organising involves choosing priorities, sequencing actions and keeping track of what remains. A person may understand a task yet struggle to start, remember or complete it reliably. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-adult-distraction.png": {
    "title": "Adult distractibility: follow the switch and return",
    "width": 1024,
    "height": 1536,
    "alt": "Adult distractibility: follow the switch and return. Distractibility is the capture of attention by something outside the intended task. Clinically, the repeated pattern, difficulty returning and effect on functioning matter more than one ordinary interruption. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-adult-restlessness.png": {
    "title": "Adult restlessness: visible movement and inner experience",
    "width": 1024,
    "height": 1536,
    "alt": "Adult restlessness: visible movement and inner experience. In adults, hyperactivity may be less overt and include a subjective need to move or difficulty settling. Appearance alone cannot tell you how restless someone feels. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-adult-childhood.png": {
    "title": "Adult assessment: reconstruct the childhood pattern",
    "width": 1024,
    "height": 1536,
    "alt": "Adult assessment: reconstruct the childhood pattern. ADHD is a neurodevelopmental condition. Several symptoms must have been present before age 12, even if no one recognised or diagnosed ADHD at the time. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-rules.png": {
    "title": "ADHD diagnostic criteria: understand A to E",
    "width": 1024,
    "height": 1536,
    "alt": "ADHD diagnostic criteria: understand A to E. Diagnostic criteria define the pattern that must be established, not a checklist that replaces clinical judgement. All five groups of requirements, A to E, must be considered together. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-settings.png": {
    "title": "Settings and impairment: two different questions",
    "width": 1024,
    "height": 1536,
    "alt": "Settings and impairment: two different questions. Criterion C asks where several symptoms occur. Criterion D asks how those symptoms interfere with everyday functioning. Being present in a setting and causing an important consequence are not identical statements. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-assessment.png": {
    "title": "How a clinical ADHD assessment comes together",
    "width": 1024,
    "height": 1536,
    "alt": "How a clinical ADHD assessment comes together. An ADHD diagnosis is made by an appropriately qualified professional with training and expertise. No single questionnaire, photograph or ordinary observation can establish it. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-presentations.png": {
    "title": "Three ADHD presentations: count both symptom domains",
    "width": 1024,
    "height": 1536,
    "alt": "Three ADHD presentations: count both symptom domains. A presentation describes which symptom-domain thresholds have been met during the past six months. It is not a fixed personality type or something that can be recognised from a person's appearance. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-life-course.png": {
    "title": "ADHD across life: demands, symptoms and support",
    "width": 1024,
    "height": 1536,
    "alt": "ADHD across life: demands, symptoms and support. ADHD experiences can change as development, responsibilities, environments and available support change. A first recognition in adulthood is not the same as proof that the difficulties began then. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-stigma.png": {
    "title": "Stigma and self-belief: understand and interrupt a cycle",
    "width": 1024,
    "height": 1536,
    "alt": "Stigma and self-belief: understand and interrupt a cycle. Stigma involves negative judgements or disadvantage linked to a condition or label. Repeated criticism can become self-belief, affecting emotions and future attempts; this is one possible formulation, not everyone's experience. Includes a worked illustrated sequence, clinical interpretation, assessment questions and practical next steps."
  },
  "m1-depth-overview.png": {
    "title": "Understanding ADHD: from everyday difficulty to clinical assessment",
    "width": 1536,
    "height": 1024,
    "alt": "Understanding ADHD: from everyday difficulty to clinical assessment. An illustrated learning map explains the two symptom domains, childhood and adult examples, the diagnostic requirements, and how assessment links evidence to useful support."
  }
};
function start(){
 var root=document.getElementById('m1');if(!root)return;
 function scan(){
  root.querySelectorAll('img[src*="m1-depth-"]').forEach(function(img){
   var file=img.getAttribute('src').split('?')[0].split('/').pop(),data=ASSETS[file];
   if(!data)return;
   img.width=data.width;img.height=data.height;img.alt=data.alt;
   var figure=img.closest('figure');if(!figure)return;
   figure.classList.add('m1-illustrated','fx-clinical','m1-depth-figure');
   figure.dataset.title=data.title;
   var button=img.closest('.ag-zoom-trigger');
   if(!button){
    var anchor=img.closest('a'),art=img.closest('picture')||img;
    button=document.createElement('button');button.type='button';button.className='ag-zoom-trigger';
    if(anchor&&figure.contains(anchor)){anchor.replaceWith(button);while(anchor.firstChild)button.appendChild(anchor.firstChild);}
    else {art.before(button);button.appendChild(art);}
   }
   button.setAttribute('aria-label','Enlarge teaching sheet: '+data.title);
   button.setAttribute('aria-haspopup','dialog');
  });
 }
 scan();
 var queued=false;
 new MutationObserver(function(){if(queued)return;queued=true;queueMicrotask(function(){queued=false;scan();});}).observe(root,{subtree:true,childList:true,attributes:true,attributeFilter:['src']});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();

