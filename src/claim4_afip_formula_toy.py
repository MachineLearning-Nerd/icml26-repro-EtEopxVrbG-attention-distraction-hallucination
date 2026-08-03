import json, hashlib, pathlib
# Fixed pre-softmax visual logits: 3 heads x 4 image tokens; source Eq. 2,6,8.
B=[[.2,.8,-.1,.3],[.4,.6,.2,-.2],[.1,.9,.0,.4]]
history=[[[.05,.1,.15,.2] for h in range(3)] for q in range(8)]
# Relevant-history attention scores make index 2 highest for each head.
text=[[.1,.3,.9,.2,.0,.1,.2,.0] for h in range(3)]
alpha=.5; gamma=.25; H=3; top=[0,1,2]
def run(text_peak, tau):
 avg=[sum(abs(B[h][i]) for h in top)/H for i in range(4)]
 var=[sum((abs(B[h][i])-avg[i])**2 for h in top)/H for i in range(4)]
 d1=[avg[i]-alpha*var[i] for i in range(4)]
 r=[max(range(8),key=lambda q:text[h][q]) for h in range(3)]
 # Eq 8 gate D=T-V; T supplied control peak, V max visual.
 gates=[]; out=[]
 for h in range(3):
  V=max(B[h]); D=text_peak[h]-V; g=int(D<tau); gates.append(g)
  d2=[gamma*x for x in history[r[h]][h]]
  out.append([B[h][i]+g*(d1[i]+d2[i]) for i in range(4)])
 return {'text_peaks':text_peak,'tau':tau,'avg':avg,'var':var,'delta1':d1,'history_indices':r,'gates':gates,'output':out}
active=run([.7,.65,.8],.5); inactive=run([2.,2.,2.],.5)
out={'protocol':{'window':8,'alpha':alpha,'gamma':gamma,'top_k':3,'scope':'fixed-logit AFIP Eq2/6/8 formula toy; no LLaVA/model/benchmark'},'active':active,'inactive_control':inactive}
p=pathlib.Path('outputs/claim4_afip_formula_toy'); (p/'raw.json').write_text(json.dumps({'B':B,'history':history,'text':text},indent=2));(p/'summary.json').write_text(json.dumps(out,indent=2))
(p/'PROTOCOL.md').write_text('Fixed deterministic logits, Eq.2/6/8 source mapping. Control forces D>=tau, hence correction must be disabled. Not an end-to-end MLLM result.\n')
(p/'SHA256SUMS').write_text(''.join(hashlib.sha256((p/x).read_bytes()).hexdigest()+'  '+x+'\n' for x in ['raw.json','summary.json','PROTOCOL.md']))
