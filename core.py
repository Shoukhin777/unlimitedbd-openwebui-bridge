# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import http.client,ssl,os
from urllib.parse import urlsplit,urlencode
def origin(s):
    if not isinstance(s,str) or len(s)>1000 or any(ord(c)<=32 or ord(c)==127 for c in s) or "\\" in s:raise ValueError("invalid origin")
    p=urlsplit(s)
    if p.scheme not in ("http","https") or not p.hostname or p.username is not None or p.password is not None or p.path not in ("","/") or p.query or p.fragment:raise ValueError("root origin required")
    if p.scheme=="http" and p.hostname not in ("127.0.0.1","::1"):raise ValueError("HTTPS required")
    return p.scheme,p.hostname,p.port if p.port is not None else 443 if p.scheme=="https" else 80
def request(url,path,body=None,token=None,timeout=10):
    scheme,host,port=origin(url);headers={"Accept":"application/json","Accept-Encoding":"identity","Connection":"close"}
    if token:
        if not isinstance(token,str) or len(token)>4096 or not token.isascii() or any(ord(c)<=32 or ord(c)==127 for c in token):raise ValueError("invalid token")
        headers["Authorization"]="Bearer "+token
    conn=http.client.HTTPSConnection(host,port,context=ssl.create_default_context(),timeout=timeout) if scheme=="https" else http.client.HTTPConnection(host,port,timeout=timeout)
    try:
        if body is not None:headers["Content-Type"]="application/json";payload=json.dumps(body,allow_nan=False).encode("utf-8")
        else:payload=None
        conn.request("POST" if payload is not None else "GET",path,body=payload,headers=headers)
        r=conn.getresponse()
        if r.status!=200 or r.getheader("Content-Encoding","identity").lower()!="identity":raise ValueError("request refused")
        b=r.read(2097153)
        if len(b)>2097152:raise ValueError("response limit")
        return json.loads(b.decode("utf-8"))
    finally:conn.close()
def run(d):
    model=text(d["model"],200);p=text(d["prompt"],8000);n=num(d["max_tokens"],1,1024)
    return {"model":model,"messages":[{"role":"user","content":p}],"stream":False,"max_tokens":n}
def normalize(r):
    c=r["choices"]
    if not isinstance(c,list) or len(c)!=1 or c[0]["message"].get("tool_calls"):raise ValueError("unexpected response")
    t=c[0]["message"]["content"]
    if not isinstance(t,str) or len(t)>64000:raise ValueError("invalid text")
    return {"text":t,"finish_reason":c[0].get("finish_reason")}
def live(d,url):
    token=os.environ.get("OPENWEBUI_ACCESS_TOKEN")
    if not token:raise ValueError("token required")
    return normalize(request(url,"/api/chat/completions",run(d),token=token,timeout=60))
