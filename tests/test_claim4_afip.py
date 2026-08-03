import json
x=json.load(open('outputs/claim4_afip_formula_toy/summary.json'))
assert x['active']['gates']==[1,1,1]
assert x['inactive_control']['gates']==[0,0,0]
assert x['inactive_control']['output'][0]==[.2,.8,-.1,.3]
