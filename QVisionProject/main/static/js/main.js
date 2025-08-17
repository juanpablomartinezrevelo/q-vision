document.addEventListener('DOMContentLoaded', function(){
  const openLogin = document.getElementById('openLogin');
  const loginModal = document.getElementById('loginModal');
  const closeLogin = document.getElementById('closeLogin');

  if(openLogin){
    openLogin.addEventListener('click', (e)=>{
      e.preventDefault();
      loginModal.setAttribute('aria-hidden','false');
    });
  }
  if(closeLogin){
    closeLogin.addEventListener('click', ()=> loginModal.setAttribute('aria-hidden','true'));
  }
  window.addEventListener('click', (e)=>{
    if(e.target === loginModal) loginModal.setAttribute('aria-hidden','true');
  });
});


document
    .getElementById('route-select')
    .addEventListener('change', function() {
      const destino = this.value;
      if (destino) {
        window.location.href = destino;
      }
});


