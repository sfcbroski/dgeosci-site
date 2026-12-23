// ---------------------------------------------------------------
// CONTACT FORM ADDRESS
// Paste the Formspree address between the quotes, for example
// 'https://formspree.io/f/abcdwxyz'. While it is empty, the form
// opens the visitor's own email app instead.
var FORM_ADDRESS='https://formspree.io/f/xvkrvlan';
// ---------------------------------------------------------------
(function(){
  var head=document.querySelector('.head'),b=document.querySelector('.burger');
  if(b){
    var set=function(o){head.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');document.body.style.overflow=o?'hidden':'';};
    b.addEventListener('click',function(){set(!head.classList.contains('open'));});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&head.classList.contains('open')){set(false);b.focus();}});
    window.addEventListener('resize',function(){if(window.innerWidth>767)set(false);});
  }
  var f=document.getElementById('contact-form');
  if(f){
    var to=['brian','dgeosci.com'].join('@'),note=document.getElementById('contact-note'),btn=f.querySelector('button');
    var v=function(n){return f.elements[n].value.trim();};
    var say=function(before,after,bad){
      note.textContent=before;
      if(after!==undefined){var a=document.createElement('a');a.href='mailto:'+to;a.textContent=to;note.append(a,after);}
      note.classList.toggle('err',!!bad);note.hidden=false;note.scrollIntoView({block:'nearest'});
    };
    var byEmailApp=function(){
      var body=v('message')+'\n\n'+v('first')+' '+v('last')+'\n'+v('email');
      say('Your email app should open with your message ready. Press send there to finish. If nothing opens, write to ','.');
      window.location.href='mailto:'+to+'?subject='+encodeURIComponent(v('topic'))+'&body='+encodeURIComponent(body.replace(/\n/g,'\r\n'));
    };
    f.addEventListener('submit',function(e){
      e.preventDefault();
      if(btn.disabled)return;
      if(!FORM_ADDRESS){byEmailApp();return;}
      note.hidden=true;btn.disabled=true;btn.textContent='Sending…';
      fetch(FORM_ADDRESS,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}}).then(function(r){
        if(!r.ok)throw new Error(r.status);
        f.reset();say('Thank you. Your message was sent, and we’ll get back to you by email.');
      }).catch(function(){
        say('Your message didn’t go through. Try again in a minute, or write to ','.',true);
      }).then(function(){btn.disabled=false;btn.textContent='Submit';});
    });
  }
})();
