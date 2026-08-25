
(()=>{const bar=document.getElementById("algstudy-toolbar");if(!bar)return;
const full=document.getElementById("algstudy-full");
document.getElementById("algstudy-back").onclick=()=>location.href="/";
document.getElementById("algstudy-hide").onclick=()=>bar.remove();
async function toggle(){try{if(!document.fullscreenElement)await document.documentElement.requestFullscreen();else await document.exitFullscreen()}catch(e){alert("Fullscreen was blocked. Press F11 instead.")}}
full.onclick=toggle;
const f=document.getElementById("algstudy-focus");
document.getElementById("algstudy-focus-full")?.addEventListener("click",async()=>{await toggle();f?.remove()});
document.getElementById("algstudy-focus-cancel")?.addEventListener("click",()=>f?.remove());
})();
