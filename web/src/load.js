// A new page and its JSON assets can reach a CDN edge a few seconds apart.
// Keep the filename pinned to the page version throughout the retry.
export async function load(url, request=fetch, pause=ms=>new Promise(resolve=>setTimeout(resolve,ms))){
  const backoff=[300,1100,3000]
  for(let i=0; ;i++){
    let response
    try {
      response=await request(i?url+'?retry='+i:url, i?{cache:'reload'}:undefined)
      if(response.ok)return await response.json()
    } catch(error) {
      // A broken connection can interrupt the body after the headers arrived.
      if(error.name==='AbortError'||i===backoff.length)throw error
    }
    if(i===backoff.length || response && !response.ok && response.status!==404 && response.status<500)
      throw new Error('Cannot load '+url+' ('+(response?.status||'network')+')')
    await pause(backoff[i])
  }
}
