import json,subprocess,time,sys,os
B='https://169.254.42.1:8443/api/v1'; LOG='log.json'
log=json.load(open(LOG)) if os.path.exists(LOG) else []
def call(method,path,body=None,token=None,note='',raw=None,headers=None):
    cmd=['curl','-sk','-m','60','-X',method,B+path,'-w','\n%{http_code}']
    hs=dict(headers or {})
    if body is not None: hs['Content-Type']='application/json'
    if token: hs['Authorization']='Bearer '+token
    for k,v in hs.items(): cmd+=['-H',f'{k}: {v}']
    if body is not None: cmd+=['-d',json.dumps(body)]
    if raw is not None: cmd+=['-d',raw]
    out=subprocess.run(cmd,capture_output=True,text=True).stdout
    resp,_,code=out.rpartition('\n')
    e=dict(method=method,path=path,body=body if raw is None else raw,auth=bool(token),status=code,response=resp,note=note)
    log.append(e); json.dump(log,open(LOG,'w'),indent=1)
    print(f"{method} {path} {'[token]' if token else ''} {json.dumps(body) if body is not None else (raw or '')}\n  -> {code} {resp[:700]}\n")
    try: return json.loads(resp)
    except Exception: return {}
