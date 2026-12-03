import json, pathlib
base=pathlib.Path(__file__).resolve().parent.parent
root=base/'panels'
root.mkdir(exist_ok=True)
catalog=json.loads((base/'data/catalog.json').read_text())
labels={'defaults':'默认站点','iran':'伊朗','russia':'俄罗斯','china':'中国','brazil':'巴西','india':'印度','nigeria':'尼日利亚','germany':'德国','albania':'阿尔巴尼亚','kosovo':'科索沃','thailand':'泰国','mexico':'墨西哥','greece':'希腊','indonesia':'印度尼西亚','france':'法国','ai':'AI','social':'社交','productivity':'效率工具','education':'教育','streaming':'视频流媒体','music':'音乐','sports':'体育','travel':'旅行','gaming':'游戏','developer':'开发者','cloud':'云服务','finance':'金融','crypto':'加密货币','ecommerce':'电商','news':'新闻'}
script='''// 检测 IPCheck.ing 使用的站点图标地址；仅表示该 URL 的 HTTP 响应。\n(function () {\n  var options;\n  try { options = JSON.parse($argument); }\n  catch (e) { $done({content: "配置错误", backgroundColor: "#8E8E93"}); return; }\n  var start = Date.now();\n  $httpClient.get({url: options.url, timeout: 8, "binary-mode": true, "auto-cookie": false}, function (error, response) {\n    if (error || !response) {\n      $done({icon: options.icon, content: "连接失败或超时", backgroundColor: "#B85C5C"});\n      return;\n    }\n    var status = response.status || response.statusCode || 0;\n    var ms = Date.now() - start;\n    var good = status >= 200 && status < 300;\n    $done({icon: options.icon, content: good ? "可访问 · " + ms + " ms" : "HTTP " + status + " · " + ms + " ms", backgroundColor: good ? "#789879" : "#B98648"});\n  });\n})();\n'''
def make(group):
    key=group['id']; members=group['members']; tiles=[]; providers={}
    for m in members:
        name='ipcheck-'+m['id']
        tiles.append({'name':name,'title':m['name'],'content':'等待检测','icon':'https://ipcheck.ing/favicons/'+m['id']+'.png','backgroundColor':'#8E8E93','collapsed':True,'interval':600,'argument':json.dumps({'url':m['url'],'icon':'https://ipcheck.ing/favicons/'+m['id']+'.png'},ensure_ascii=False,separators=(',',':'))})
        providers[name]={'payload':script}
    obj={'name':'IPCheck 连通性 - '+labels[key], 'desc':'检测 IPCheck.ing 的站点图标地址，仅反映 HTTP 连通性。请避免同时启用含重复站点的分类。','tiles':tiles,'script-providers':providers}
    (root/(key+'.stoverride')).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
allmembers={m['id']:m for group in [ {'members':catalog['defaults']} ] + catalog['lists'] for m in group['members']}
common_ids=['google','github','cloudflare','claude','wechat','gemini','deepseek','perplexity','kimi','qwen','telegram','whatsapp','instagram','x','discord','reddit','bilibili','baidu','xiaohongshu','tiktok','spotify','disneyplus','dockerhub','stackoverflow']
make({'id':'defaults','members':[allmembers[x] for x in common_ids]})
for group in catalog['lists']: make(group)
print('分类:',len(catalog['lists']),'总条目:',sum(len(x['members']) for x in catalog['lists']))
