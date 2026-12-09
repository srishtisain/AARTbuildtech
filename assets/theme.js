(function(){
  // ---- shared: submit + notification dialog ----
  window.aartSubmit=function(url,fd){
    return fetch(url,{method:'POST',body:fd,headers:{Accept:'application/json'}}).then(function(r){
      return r.text().then(function(t){
        var j=null;try{j=JSON.parse(t)}catch(e){}
        if(j)return {ok:!!j.ok&&r.ok,message:j.message||'Something went wrong.',detail:j.detail||''};
        return {ok:false,message:'The form handler (send-mail.php) did not respond correctly.',detail:'HTTP '+r.status+(r.status===404?' - send-mail.php not found on this server (upload it next to index.html).':r.status===500?' - the server returned an error without details. Check that the latest send-mail.php and mail-config.php are uploaded, and the hosting error log.':' - PHP may not be enabled on this server.')};
      });
    }).catch(function(){return {ok:false,message:'Could not reach the server. Please check your internet connection.',detail:'Network error'}});
  };
  window.aartNotify=function(ok,title,msg,detail,name){
    var old=document.getElementById('anotify');if(old)old.remove();
    var d=document.createElement('dialog');d.id='anotify';d.className='anotify '+(ok?'ok':'bad');
    var ico=ok?'<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>':'<svg viewBox="0 0 24 24"><path d="M12 7v6M12 17h.01"/></svg>';
    var body=ok
      ?'<p>Your enquiry has been sent to the AART team. We will contact you shortly on the phone number or email you shared.</p>'
      :'<p>'+msg+'</p>'+(detail?'<p class="why"><b>Reason:</b> '+String(detail).replace(/[<>&]/g,function(c){return {'<':'&lt;','>':'&gt;','&':'&amp;'}[c]})+'</p>':'')+'<p>Please try again, or call <a href="tel:+918796404635">+91 8796404635</a> / email <a href="mailto:info@aartgroup.in">info@aartgroup.in</a>.</p>';
    d.innerHTML='<div class="ai">'+ico+'</div><h3>'+(ok?'Thank you'+(name?', '+String(name).split(' ')[0].replace(/[<>&]/g,''):'')+'!':'Enquiry not sent')+'</h3>'+body+'<button type="button" class="abtn'+(ok?'':' dark')+'">'+(ok?'Done':'Close')+'</button>';
    document.body.appendChild(d);
    d.querySelector('button').addEventListener('click',function(){d.close()});
    d.addEventListener('click',function(e){if(e.target===d)d.close()});
    d.addEventListener('close',function(){d.remove()});
    if(d.showModal)d.showModal();else d.setAttribute('open','');
    d.querySelector('button').focus();
  };
  var h=document.querySelector('.aheader'),b=document.querySelector('.amenu'),n=h&&h.querySelector('nav');
  if(b&&n){
    b.addEventListener('click',function(){b.setAttribute('aria-expanded',n.classList.toggle('open'))});
    n.addEventListener('click',function(e){if(e.target.closest('a')){n.classList.remove('open');b.setAttribute('aria-expanded','false')}});
  }
  if(h){var f=function(){var d=document.documentElement,m=d.scrollHeight-d.clientHeight;h.style.setProperty('--p',(m>0?d.scrollTop/m*100:0)+'%')};addEventListener('scroll',f,{passive:true});f()}
  // scroll animation: tag titles / sub titles / descriptions that are not already inside a reveal block
  var home=document.querySelector('.home');
  if(home){
    home.querySelectorAll('main section:not(.hero) :is(h1,h2,h3,h4,p,.eyebrow,.lead,.sub,.ctas,.dir-head,.posts-head,.brand-head)').forEach(function(el){
      if(el.closest('.reveal,.rv,.dmodal,.hero,.cta-band .ctas,form'))return;
      el.classList.add('rv');
    });
    // stagger siblings
    home.querySelectorAll('.rv').forEach(function(el){
      var p=el.parentElement,i=Array.prototype.indexOf.call(p.children,el);el.style.transitionDelay=Math.min(i,5)*90+'ms';
    });
    home.querySelectorAll('.reveal').forEach(function(el){
      var p=el.parentElement,sib=Array.prototype.filter.call(p.children,function(c){return c.classList.contains('reveal')});
      var i=sib.indexOf(el);if(i>0)el.style.transitionDelay=Math.min(i,5)*90+'ms';
    });
  }
  var targets=document.querySelectorAll('.home .reveal,.home .rv');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    targets.forEach(function(el){io.observe(el)});
  }else targets.forEach(function(el){el.classList.add('in')});
  // page loader (home): hide once loaded, but show at least ~1s
  var L=document.getElementById('aloader');
  if(L){
    var t0=window.__aloaderStart||Date.now(),hide=function(){var w=Math.max(0,1100-(Date.now()-t0));setTimeout(function(){L.classList.add('done');document.documentElement.classList.remove('is-loading');setTimeout(function(){L.remove()},900)},w)};
    if(document.readyState==='complete')hide();else addEventListener('load',hide);
  }
  // duplicate marquee set for a seamless loop
  var t=document.querySelector('.track');
  if(t&&!t.dataset.d){t.dataset.d=1;
    var orig=Array.prototype.slice.call(t.children),m=t.parentElement,add=function(){orig.forEach(function(c){var k=c.cloneNode(true);k.setAttribute('aria-hidden','true');t.appendChild(k)})};
    // repeat the set until one half of the track is wider than the visible strip, then double it so the -50% loop never shows a gap
    var reps=1,one=t.scrollWidth||1;while(one*reps<(m.offsetWidth||innerWidth)+one&&reps<8){add();reps++}
    var cnt=t.children.length;for(var i=0;i<cnt;i++){var k=t.children[i].cloneNode(true);k.setAttribute('aria-hidden','true');t.appendChild(k)}
    t.style.animationDuration=(46*reps)+'s'}
  // touch screens: highlight the brand card / director nearest the middle of the screen, like desktop hover
  if(window.matchMedia&&matchMedia('(hover:none)').matches&&'IntersectionObserver' in window){
    var act=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('is-active',e.isIntersecting)})},{rootMargin:'-42% 0px -42% 0px'});
    document.querySelectorAll('.home .brand-grid article,.home .director').forEach(function(el){act.observe(el)});
  }
  // footer email: on computers open Gmail compose (signed-in account) in a new tab; phones keep mailto, which opens the default mail app
  document.querySelectorAll('footer a[href^="mailto:"]').forEach(function(a){
    a.addEventListener('click',function(e){
      var mobile=/Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent)||(window.matchMedia&&matchMedia('(hover:none)').matches);
      if(mobile)return;
      var to=a.getAttribute('href').replace(/^mailto:/,'').split('?')[0];
      var w=window.open('https://mail.google.com/mail/?view=cm&fs=1&to='+encodeURIComponent(to),'_blank');
      if(w){try{w.opener=null}catch(x){}e.preventDefault()}
    });
  });
  // footer phone: phones open the dialer (tel:); computers copy the number and show a short note
  document.querySelectorAll('footer a[href^="tel:"]').forEach(function(a){
    a.addEventListener('click',function(e){
      var mobile=/Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent)||(window.matchMedia&&matchMedia('(hover:none)').matches);
      if(mobile)return;
      var num=a.textContent.trim()||a.getAttribute('href').replace(/^tel:/,'');
      var show=function(msg){var t=document.createElement('div');t.className='copy-toast';t.setAttribute('role','status');t.textContent=msg;document.body.appendChild(t);requestAnimationFrame(function(){t.classList.add('on')});setTimeout(function(){t.classList.remove('on');setTimeout(function(){t.remove()},400)},2600)};
      if(navigator.clipboard&&window.isSecureContext){e.preventDefault();navigator.clipboard.writeText(num).then(function(){show('Number copied: '+num)},function(){show('Call us: '+num)})}
      else{e.preventDefault();var ta=document.createElement('textarea');ta.value=num;ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();var ok=false;try{ok=document.execCommand('copy')}catch(x){}ta.remove();show(ok?'Number copied: '+num:'Call us: '+num)}
    });
  });
  // director modals
  document.querySelectorAll('[data-dir]').forEach(function(btn){btn.addEventListener('click',function(){var d=document.getElementById(btn.dataset.dir);if(d&&d.showModal)d.showModal()})});
  document.querySelectorAll('.dmodal').forEach(function(d){
    d.addEventListener('click',function(e){if(e.target===d||e.target.closest('[data-x]'))d.close()});
  });
  // phone fields: digits only (optional leading +), 10 digits, or up to 15 after +
  document.querySelectorAll('input[type=tel],input[name=phone]').forEach(function(i){
    i.setAttribute('inputmode','numeric');i.setAttribute('autocomplete','tel');i.setAttribute('maxlength','16');
    i.setAttribute('pattern','(\\+[0-9]{10,15}|[0-9]{10})');i.setAttribute('title','Enter a 10-digit mobile number, or + and country code followed by the number');
    if(!i.placeholder)i.placeholder='10-digit mobile number';
    var fix=function(){var v=i.value,plus=v.charAt(0)==='+',d=v.replace(/\D/g,'').slice(0,plus?15:10);var n=(plus?'+':'')+d;if(n!==v)i.value=n};
    i.addEventListener('input',fix);i.addEventListener('paste',function(){setTimeout(fix,0)});
  });
  // enquiry form (home): posts to send-mail.php -> info@aartgroup.in
  var f=document.getElementById('enquiry');
  if(f)f.addEventListener('submit',function(e){
    e.preventDefault();
    var s=document.getElementById('status'),btn=f.querySelector('button[type=submit]'),lab=btn.textContent;
    var fd=new FormData(f);fd.set('page','index.html');
    btn.disabled=true;btn.textContent='Sending…';s.className='note';
    window.aartSubmit('send-mail.php',fd).then(function(res){
      if(res.ok){f.reset();s.textContent='Thank you. Your enquiry has been sent.';s.style.color='#1a7f37'}
      else{s.textContent=res.message;s.style.color='#b3261e'}
      window.aartNotify(res.ok,'',res.message,res.detail,fd.get('name'));
      btn.disabled=false;btn.textContent=lab;
    });
  });
})();
