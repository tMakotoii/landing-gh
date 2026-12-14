const root=document.documentElement
try{root.dataset.mode=localStorage.getItem('theme')||''}catch{}
document.querySelector('#theme').onclick=()=>{
 root.dataset.mode=getComputedStyle(root).colorScheme==='dark'?'light':'dark'
 try{localStorage.setItem('theme',root.dataset.mode)}catch{}
}
