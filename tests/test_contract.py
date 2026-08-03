import json
p='contract/live_claims.json'
d=json.load(open(p)); assert d['openreview_id']=='EtEopxVrbG'; assert len(d['claims'])==6
