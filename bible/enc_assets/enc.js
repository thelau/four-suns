/* Four Suns Encyclopedia: shared behaviour (contents tracking, phone menu, lightbox, legacy #world links on the hub).
   Pages are complete without this script; it only adds the lightbox and the "you are here" state. Source: bible/enc_assets/enc.js */
(function(){
"use strict";
var $=function(s,r){return (r||document).querySelector(s)}, $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var page=$("[data-page]"), kind=page?page.getAttribute("data-page"):"";

/* hub: old single-page links such as #inca or #inca/history go to the world page */
if(kind==="hub"&&location.hash.length>1){
  var parts=location.hash.slice(1).split("/"), a=$('a[data-world="'+parts[0].replace(/[^a-z]/g,"")+'"]');
  if(a){location.replace(a.getAttribute("href")+(parts[1]?"#"+parts[1].replace(/[^a-z0-9_-]/gi,""):""));return}
}

/* world pages: highlight the current chapter in the rail and in the phone menu */
var secs=$$(".chhead[data-ch], .sec[data-ch]"), lis=$$(".toc li[data-ch], .tocm li[data-ch]"), cur=$(".tocm .cur"), tocm=$(".tocm");
function setOn(ch,sid){
  lis.forEach(function(li){li.classList.toggle("on",li.getAttribute("data-ch")===ch)});
  $$(".toc a[data-sec]").forEach(function(a){a.classList.toggle("on",a.getAttribute("data-sec")===sid)});
  var li=lis.filter(function(l){return l.getAttribute("data-ch")===ch})[0];
  if(cur&&li)cur.textContent=li.getAttribute("data-title");
}
/* the current place = the last chapter head or section whose top has passed the sticky bars */
var last="", tick=false;
function track(){
  tick=false; var line=(tocm&&tocm.offsetParent?tocm.getBoundingClientRect().bottom:72)+40, hit=secs[0];
  for(var i=0;i<secs.length;i++){if(secs[i].getBoundingClientRect().top<=line)hit=secs[i];else break}
  if(window.innerHeight+window.scrollY>=document.documentElement.scrollHeight-4)hit=secs[secs.length-1];
  var key=hit?hit.id:""; if(hit&&key!==last){last=key;setOn(hit.getAttribute("data-ch"),hit.classList.contains("sec")?hit.id:"")}
}
if(secs.length){window.addEventListener("scroll",function(){if(!tick){tick=true;requestAnimationFrame(track)}},{passive:true});window.addEventListener("resize",track);track()}
/* deep links (#transport): land on the section again once web fonts and images above it have settled */
if(location.hash.length>1){var tgt=document.getElementById(location.hash.slice(1));
  if(tgt){var again=function(){tgt.scrollIntoView({block:"start"})};if(document.fonts&&document.fonts.ready)document.fonts.ready.then(again);window.addEventListener("load",again)}}
if(tocm)tocm.addEventListener("click",function(e){if(e.target.closest("a"))tocm.open=false});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&tocm&&tocm.open)tocm.open=false});

/* lightbox: a tile opens its full-resolution file; ctrl/cmd-click still opens the file in a new tab */
var lb=document.createElement("div");lb.id="lb";lb.setAttribute("role","dialog");lb.setAttribute("aria-modal","true");lb.setAttribute("aria-label","Full-size image");
lb.innerHTML='<button type="button" aria-label="Close (Esc)">&times;</button><img alt=""><small></small>';document.body.appendChild(lb);
var lbi=$("img",lb), lbs=$("small",lb), lbb=$("button",lb), opener=null;
function closeLb(){if(!lb.classList.contains("on"))return;lb.classList.remove("on");lbi.removeAttribute("src");if(opener)opener.focus();opener=null}
function setCap(t,msg){lbs.textContent=msg;var a=document.createElement("a");a.href=t.getAttribute("data-full");a.target="_blank";a.rel="noopener";a.textContent="open the file";lbs.appendChild(document.createTextNode(" · "));lbs.appendChild(a)}
document.addEventListener("click",function(e){
  var t=e.target.closest("[data-full]");
  if(t&&!(e.metaKey||e.ctrlKey||e.shiftKey)){
    e.preventDefault();opener=t;var th=t.querySelector("img"), cap=t.getAttribute("data-cap")||"";
    lbs.textContent="Loading full resolution…";lbi.alt=cap;
    lbi.onload=function(){setCap(t,cap+" · tap outside or press Esc to close")};
    lbi.onerror=function(){if(th){lbi.onerror=null;lbi.src=th.currentSrc||th.src;lbs.textContent="Full resolution is not available here; showing the display copy. Tap to close"}};
    lbi.src=t.getAttribute("data-full");lb.classList.add("on");lbb.focus();return;
  }
  if(lb.classList.contains("on")&&!e.target.closest("#lb small a"))closeLb();
});
document.addEventListener("keydown",function(e){if(e.key==="Escape")closeLb();if(e.key==="Tab"&&lb.classList.contains("on")){e.preventDefault();lbb.focus()}});
})();
