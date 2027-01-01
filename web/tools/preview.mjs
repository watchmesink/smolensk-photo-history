// Serve a local build only. Railway hosts the static output directly.
import { createServer } from 'node:http'
import { readFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
const dir=fileURLToPath(new URL('../dist/',import.meta.url))
const types={json:'application/json',html:'text/html; charset=utf-8',js:'text/javascript',css:'text/css',svg:'image/svg+xml',woff2:'font/woff2',txt:'text/plain; charset=utf-8'}
const port=Number(process.env.PORT||4189)
const server=createServer(async (req,res)=>{
  let p
  try {p=new URL(req.url,'http://localhost').pathname.slice(1)||'index.html'}catch{}
  const mime=types[p?.split('.').pop()]
  if(!['GET','HEAD'].includes(req.method)||!p||!mime||!/^[a-zA-Z0-9._-]+$/.test(p)){res.writeHead(404);res.end();return}
  try{
    const b=await readFile(dir+p)
    res.writeHead(200,{'Content-Type':mime,'Content-Length':b.length,'Cache-Control':'no-store'})
    res.end(req.method==='HEAD'?undefined:b)
  }catch{res.writeHead(404);res.end()}
})
server.listen(port,'127.0.0.1',()=>console.log('Photo atlas preview at http://127.0.0.1:'+port))
