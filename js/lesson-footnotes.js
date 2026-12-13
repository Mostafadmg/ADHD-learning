/* Keep citations in References, not as small-print lesson footers.
   This is a presentation rule: source data and clinical teaching remain intact. */
(function(){
  'use strict';

  function decide(info){
    var text=(info.text||'').replace(/\s+/g,' ').trim();
    var classes=(' '+(info.classes||'')+' ');
    function has(name){return classes.indexOf(' '+name+' ')!==-1;}
    if(info.tag==='DETAILS'){
      return /^(?:sources?|references?)\b/i.test(info.summary||'')?'archive':null;
    }
    /* These four source paragraphs also qualify the mechanism. Keep that
       qualification as normal teaching content instead of deleting it. */
    if(has('mech-src2')){
      if(/Concerta/i.test(text))return {teaching:'The mode of therapeutic action in ADHD is not known. The transporter diagram is a simplified pharmacology model.'};
      if(/Elvanse/i.test(text))return {teaching:'VMAT2 and transporter-reversal detail is a simplified textbook pharmacology model.'};
      if(/Atomoxetine/i.test(text))return {teaching:'The “prefrontal dopamine via NET” point is a simplified pharmacology model.'};
      if(/Intuniv/i.test(text))return {teaching:'The mode of action of guanfacine in ADHD is not fully established. The HCN/cAMP model is simplified and preclinical.'};
      return null;
    }
    if(has('imc-note')){
      if(/The optimal dose differs/.test(text))return {teaching:'The optimal dose differs between people and cannot be predicted from weight or age: it is found by careful titration.',intro:true};
      if(/^Teaching (?:model|tool)\b/i.test(text))return 'remove';
    }
    if(has('pw2-note')&&/^Teaching summary/.test(text)){
      var safety=text.match(/Medicines can be off-label.*$/);
      return safety?{teaching:safety[0]}:'remove';
    }
    if(has('src')||has('cost-src')||has('m9a-src')||has('diet-source'))return 'remove';
    if(/^(?:sources?|references?)\s*[:.]/i.test(text))return 'remove';
    if(/^(?:Symptoms are paraphrased|DSM-5-TR wording is paraphrased|NICE references are to|Answers summarise the cited sources)/i.test(text))return 'remove';
    if(has('lab-note')&&/^Teaching aid, not diagnostic\./i.test(text))return 'remove';
    if(has('xp-note')&&/^Educational summary\. Frequencies are not quoted/i.test(text))return 'remove';
    if(has('gst-small')&&/^Illustrative examples?, not (?:a )?real patients?\./i.test(text)){
      var remaining=text.replace(/^Illustrative examples?, not (?:a )?real patients?\.\s*/i,'');
      return remaining?{teaching:remaining}:'remove';
    }
    if(has('ag-mini')&&/\s+Sources?:\s/i.test(text)){
      return {teaching:text.replace(/\s+Sources?:\s.*$/i,'')};
    }
    return null;
  }

  if(typeof module==='object'&&module.exports){module.exports={decide:decide};return;}

  var candidates='p,small,em,.src,span.ag-mini,svg text,details.sources-d,details.xp-src,details.ag-src,.diet-source,.m9a-src';
  var archived=new Set();

  function archive(el){
    var refs=document.getElementById('refs');
    if(!refs){el.remove();return;}
    var key=el.textContent.replace(/\s+/g,' ').trim();
    if(archived.has(key)){el.remove();return;}
    archived.add(key);
    var host=document.getElementById('lesson-reference-archive');
    if(!host){
      host=document.createElement('div');host.id='lesson-reference-archive';
      var heading=document.createElement('h2');heading.textContent='References by module and lesson';host.appendChild(heading);refs.appendChild(host);
    }
    var section=el.closest('main>section'),lesson=el.closest('.lesson');
    var summary=el.querySelector('summary');
    if(summary){
      var label=section&&(section.querySelector('.mod-head h1,.mod-head h2,h1,h2')||{}).textContent;
      summary.textContent=(label||'Course')+(lesson?' · '+lesson.dataset.title:'')+' — '+summary.textContent.trim();
    }
    el.open=false;host.appendChild(el);
  }

  function clean(root){
    if(!root||root.nodeType!==1||root.closest('#refs'))return;
    var nodes=Array.from(root.querySelectorAll(candidates));
    if(root.matches(candidates))nodes.unshift(root);
    nodes.forEach(function(el){
      if(!el.isConnected||!el.closest('.lesson'))return;
      var summary=el.matches('details')&&el.querySelector('summary');
      var action=decide({tag:el.tagName,classes:typeof el.className==='string'?el.className:'',text:el.textContent,summary:summary?summary.textContent.trim():''});
      if(action==='archive'){archive(el);return;}
      if(action==='remove'){
        if(el.tagName==='EM'&&el.previousSibling&&el.previousSibling.nodeName==='BR')el.previousSibling.remove();
        el.remove();return;
      }
      if(action&&action.teaching){
        el.textContent=action.teaching;el.className='callout';
        if(action.intro){var intro=el.closest('.cu,.imc')?.querySelector('.imc-head');if(intro)intro.appendChild(el);}
      }
    });
    /* Reference-only links below posters and examples: retain the original
       image link and the actual clinical explanation beside the links. */
    var linkBoxes=Array.from(root.querySelectorAll('.course-poster-links,.m1-example-note'));
    if(root.matches('.course-poster-links,.m1-example-note'))linkBoxes.unshift(root);
    linkBoxes.forEach(function(box){
      if(!box.closest('.lesson'))return;
      box.querySelectorAll('a[href^="https://"],a[href="#refs"]').forEach(function(a){a.remove();});
      Array.from(box.childNodes).forEach(function(n){if(n.nodeType===3&&/^[\s·|]*$/.test(n.textContent))n.remove();});
      if(!box.textContent.trim())box.remove();
    });
  }

  function start(){
    var main=document.querySelector('main');if(!main)return;
    clean(main);
    /* Quiz feedback, assessment steps and form panels render on demand. Only
       inspect new lesson content, never the reference archive or navigation. */
    var pending=new Set(),queued=false;
    new MutationObserver(function(records){
      records.forEach(function(record){record.addedNodes.forEach(function(n){
        if(n.nodeType===1&&!n.closest('#refs')&&(n.closest('.lesson')||n.querySelector('.lesson')))pending.add(n);
      });});
      if(queued||!pending.size)return;queued=true;
      queueMicrotask(function(){queued=false;var batch=Array.from(pending);pending.clear();batch.forEach(clean);});
    }).observe(main,{childList:true,subtree:true});
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
