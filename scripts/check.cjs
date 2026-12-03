const fs=require('fs'), vm=require('vm'), path=require('path');
const dir=path.join(__dirname, '..', 'panels'); let count=0;
for (const f of fs.readdirSync(dir).filter(x=>x.endsWith('.stoverride'))) {
  const doc=JSON.parse(fs.readFileSync(path.join(dir,f),'utf8'));
  if(!doc.tiles.length || Object.keys(doc['script-providers']).length!==doc.tiles.length) throw Error(f);
  for (const tile of doc.tiles) {
    const args=JSON.parse(tile.argument); if(!args.url.startsWith('https://') || !tile.collapsed) throw Error(f+' '+tile.name);
    const code=doc['script-providers'][tile.name].payload;
    for (const [error,status,prefix] of [[null,200,'可访问'],[null,403,'HTTP 403'],['timeout',null,'连接失败']]) {
      let result, requests=0;
      vm.runInNewContext(code,{$argument:tile.argument,$httpClient:{get:(req,cb)=>{requests++;if(req.url!==args.url || req.timeout!==8)throw Error('request');cb(error,status===null?null:{status});}},$done:r=>{if(result)throw Error('done twice');result=r},Date});
      if(requests!==1 || result.icon!==args.icon || !result.content.startsWith(prefix))throw Error(f+' '+tile.name+' '+prefix);
    }
    count++;
  }
}
console.log('Validated', count, 'tiles across', fs.readdirSync(dir).filter(x=>x.endsWith('.stoverride')).length, 'files; success / HTTP error / timeout branches');
