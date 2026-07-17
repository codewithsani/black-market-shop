export async function api(path,options={}){
 const response=await fetch(`/api/${path.replace(/^\//,'')}`,{headers:{'Content-Type':'application/json'},...options});
 const data=await response.json();
 if(!response.ok)throw new Error(data.error||Object.values(data.fields||{}).flat().join(' ')||`Request failed: ${response.status}`);
 return data;
}
