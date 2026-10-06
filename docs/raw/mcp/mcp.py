import json,subprocess,sys
URL='http://169.254.42.1/mcp'; sid=None
def call(method,params=None,id_=1,save=None):
    global sid
    body={"jsonrpc":"2.0","method":method}
    if id_ is not None: body["id"]=id_
    if params is not None: body["params"]=params
    cmd=['curl','-s','-m','40','-D','hdr.txt','-X','POST',URL,'-H','Content-Type: application/json','-H','Accept: application/json, text/event-stream']
    if sid: cmd+=['-H','Mcp-Session-Id: '+sid]
    cmd+=['-d',json.dumps(body)]
    out=subprocess.run(cmd,capture_output=True,text=True).stdout
    payload=out; head=open('hdr.txt').read()
    for l in head.splitlines():
        if l.lower().startswith('mcp-session-id:'): sid=l.split(':',1)[1].strip()
    if save: open(save,'w').write(payload)
    try: return json.loads(payload)
    except Exception: return {'raw':payload[:500],'head':head[:300]}
if __name__=='__main__':
    scope=sys.argv[1] if len(sys.argv)>1 else 'full'
    r=call('initialize',{"protocolVersion":"2025-11-25","clientInfo":{"name":"docs-probe","version":"1.0"},"capabilities":{"experimental":{"cognitum":{"toolScope":scope}}}},1,f'initialize_{scope}.json')
    print(json.dumps(r)[:1500]); print('session',sid)
    call('notifications/initialized',None,None)
    t=call('tools/list',{},2,f'tools_list_{scope}.json'); tools=t.get('result',{}).get('tools',[])
    print(scope,'tools:',len(tools))
    for name,m in [('resources','resources/list'),('resource_templates','resources/templates/list'),('prompts','prompts/list')]:
        r=call(m,{},3,f'{name}_{scope}.json'); print(name,json.dumps(r)[:1200])
