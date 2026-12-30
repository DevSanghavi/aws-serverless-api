const out=document.getElementById("o");
document.getElementById("b").onclick=async()=>{
  out.textContent="Calling...";
  try{
    const name=encodeURIComponent(document.getElementById("n").value);
    const r=await fetch(`${API_URL}?name=${name}`);
    if(!r.ok) throw new Error("HTTP "+r.status);
    const d=await r.json();
    out.textContent=`${d.message} (${d.time_utc})`;
  }catch(e){out.textContent="Request failed: "+e.message;}
};
