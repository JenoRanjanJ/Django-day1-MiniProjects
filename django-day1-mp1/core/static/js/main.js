document.addEventListener('DOMContentLoaded',function(){
  var els=document.querySelectorAll('.card')
  els.forEach(function(e,i){e.style.animationDelay=(i*80)+'ms'; e.classList.add('fade-in')})
})
