const vm=require('vm'),fs=require('fs'),crypto=require('crypto'),assert=require('assert')
const code=fs.readFileSync(__dirname+'/../SiriV4/four.js','utf8')
const key=process.env.TESTKEY
let github=0, reply='[]',local=0,remote=0,saved='',clock=0,status=200
class Timer extends Date{static now(){return Date.now()+clock}}
async function test(input,expected){
 const ans=await new Promise((resolve,reject)=>{
  const ctx={Date:Timer,crypto:crypto.webcrypto,$argument:'pair='+key,$request:{headers:{'User-Agent':'Siri/1',Authorization:'NOT-FORWARD'},body:JSON.stringify({input:[{type:'message',message:{role:'user',content:input}}]})},$persistentStore:{read:()=>saved,write:v=>{saved=v;return true}},$done:resolve,$httpClient:{get:(o,cb)=>{
    github++
    assert.equal(o.url,'https://api.github.com/repos/scy23/siri-pocket/releases?per_page=30')
    assert.equal(o['auto-redirect'],false)
    assert(!o.body&&!o.headers.Authorization&&!JSON.stringify(o).includes(key))
    cb(null,{status:200},reply)
  },post:async(o,cb)=>{
   try{
    assert.equal(o['auto-redirect'],false)
    if(o.url.startsWith('http://')){
     local++;assert.equal(o.url,'http://127.0.0.1:18794/pair');assert(!o.body.includes(input))
     if(local>1)return cb('stopped')
     const r=await fetch(o.url,{method:'POST',body:o.body});const b=await r.text()
     assert.equal(r.status,200);assert(!b.includes('FAKE'));assert.equal((await fetch(o.url,{method:'POST',body:o.body})).status,403)
     return cb(null,{status:200},b)
    }
    remote++;assert.equal(o.url,'https://api.openai.com/v1/responses')
    assert.equal(o.headers.Authorization,'Bearer FAKE-ACCESS')
    assert(!o.body.includes('NOT-FORWARD'));assert(!o.body.includes('FAKE'))
    assert.equal(JSON.parse(o.body).model,'gpt-6.2-sol')
    cb(null,{status:status||200},status?'data: {"type":"response.output_text.delta","delta":"43"}\n\ndata: {"type":"response.completed"}\n':'data: {"type":"response.failed"}')
   }catch(e){reject(e)}
  }}}
  vm.runInNewContext(code,ctx,{timeout:2500})
 })
 assert(ans.response.body.includes(expected),expected)
}
;(async()=>{
 reply=JSON.stringify([{tag_name:'v4.1.0-beta.1'},{tag_name:'v8.0.0',draft:true},{tag_name:'v3.9.0'}])
 await test('检查更新','没有发现更新')
 reply=JSON.stringify([{tag_name:'v4.1.0'},{tag_name:'v4.1.0-beta.10'}])
 await test('检查更新','发现新版本 v4.1.0。')
 reply=JSON.stringify([{tag_name:'v4.10.0-beta.2'},{tag_name:'v4.9.0'},{tag_name:'x'}])
 await test('检查更新','发现新版本 v4.10.0-beta.2')
 reply='bad';await test('检查更新','暂时无法')
 assert.equal(github,4);assert.equal(remote+local,0)
 await test('四号状态','尚未连接')
 await test('开始','四号已连接');assert(!saved.includes('FAKE'));const copy=saved
 await test('十七加二十六','四号回答。43');assert.equal(local,1);assert.equal(remote,1)
 status=0;await test('中断','未收到完整')
 status=401;await test('测试拒绝','授权被拒绝');assert(!saved)
 saved=copy;await test('退出四号','已删除');assert(!saved)
 saved=(copy[0]==='0'?'1':'0')+copy.slice(1);await test('四号状态','尚未连接');assert(!saved)
 saved=copy;clock=1810000;await test('过期','已到期');assert(!saved);assert.equal(remote,3)
 console.log('PASS signed local setup, replay, secretbox, independent mock inference, incomplete, denial, logout, tamper, expiration')
})()
