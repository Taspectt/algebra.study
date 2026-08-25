
const help=document.getElementById("helpDialog");
document.getElementById("howButton").onclick=()=>help.showModal();
document.getElementById("closeDialog").onclick=()=>help.close();
const serverMode=()=>location.protocol==="http:"||location.protocol==="https:";
document.querySelectorAll(".open-btn").forEach(btn=>btn.onclick=e=>{
 e.preventDefault();e.stopPropagation();
 const site=btn.dataset.site;
 location.href=serverMode()?`/view/${site}/`:`./${site}/index.html`;
});
document.querySelectorAll(".full-btn").forEach(btn=>btn.onclick=e=>{
 e.preventDefault();e.stopPropagation();
 const site=btn.dataset.site;
 if(serverMode()) location.href=`/view/${site}/?focus=1`;
 else {
   const w=window.open(`./${site}/index.html`,"_blank");
   if(!w) location.href=`./${site}/index.html`;
 }
});
