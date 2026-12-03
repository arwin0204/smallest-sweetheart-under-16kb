import json,os,re,sys
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"woohoo","lonely":"beside","bored":"game"}
W=re.compile(r"[^\W_]+")
def w(t):return W.findall(t)
try:
 f=[x for x in os.listdir("/input") if x.endswith(".in")][0]
 s=open("/input/"+f,encoding="utf-8").read();o="/output/"+f[:-3]+".out"
except Exception:
 s=sys.stdin.read();o=None
c=json.loads(s);n=c["name"];h=c["history"];g=c["message"];mw=set(x.lower() for x in w(g))
r=[]
for l in h:
 if l.startswith("user: "):
  t=l[6:]
  if any(len(x)>=3 and x.lower() in mw for x in w(t)):
   r+=[x for x in w(t) if x[0].isupper() and x!="I"]
r=list(dict.fromkeys(r))
p=f"Oh {n}, {M[c['mood']]}!"
if r:p+=f" I remember {' and '.join(r)}."
last=[l[11:] for l in h if l.startswith("companion: ")]
if last and [x.lower() for x in w(p)]==[x.lower() for x in w(last[-1])]:p+=" Tell me more."
mn=[x for x in w(g) if x[0].isupper() and x!="I"]
rem=[]
for x in mn:
 if rem and len(rem[-1])+1+len(x)<=100:rem[-1]+=" "+x
 else:rem.append("noted "+x)
d=json.dumps({"reply":p,"remember":rem},ensure_ascii=False)+"\n"
if o:os.makedirs("/output",exist_ok=True);open(o,"w",encoding="utf-8").write(d)
else:sys.stdout.write(d)
