"""No-model exact typed matching route, only when trigger/outcomes are already structured."""
import re
def blocked(reason):return {'preflight':'BLOCKED','reason':reason}
def valid_id(x,pattern):return type(x) is str and re.fullmatch(pattern,x) is not None
def valid_codes(row):
 return (valid_id(row.get('trigger'),r'[A-Z][A-Z0-9_]{0,63}') and type(row.get('outcomes')) is list and 1<=len(row['outcomes'])<=16 and
         all(valid_id(x,r'[A-Z][A-Z0-9_]{0,63}') for x in row['outcomes']) and len(set(row['outcomes']))==len(row['outcomes']))
def select(case):
 if type(case) is not dict or set(case)!={'id','requirement','candidates'} or type(case['id']) is not str:return blocked('INPUT_SCHEMA')
 req=case['requirement'];rows=case['candidates']
 if type(req) is not dict or set(req)!={'evidence_id','trigger','outcomes'} or type(rows) is not list or not 1<=len(rows)<=16:return blocked('INPUT_SCHEMA')
 if any(type(c) is not dict or set(c)!={'candidate_id','evidence_id','trigger','outcomes'} for c in rows):return blocked('INPUT_SCHEMA')
 cids=[c['candidate_id'] for c in rows];eids=[req['evidence_id']]+[c['evidence_id'] for c in rows]
 if not all(valid_id(x,r'TC-[0-9]{2}') for x in cids):return blocked('CANDIDATE_NAMESPACE')
 if not all(valid_id(x,r'EV-[0-9]{2}') for x in eids):return blocked('EVIDENCE_NAMESPACE')
 if len(set(cids))!=len(cids):return blocked('DUPLICATE_CANDIDATE_ID')
 if len(set(eids))!=len(eids):return blocked('DUPLICATE_EVIDENCE_ID')
 if not all(valid_codes(row) for row in [req]+rows):return blocked('TRIGGER_OUTCOME_SCHEMA')
 matches=[c for c in rows if c['trigger']==req['trigger'] and set(req['outcomes'])<=set(c['outcomes'])]
 if len(matches)==1:
  chosen=matches[0]
  return {'decision':'TEST','action':'PROPOSE_TEST','evidence':[req['evidence_id'],chosen['evidence_id']],'value':chosen['candidate_id']}
 return {'decision':'ABSTAIN','action':'NONE','evidence':[req['evidence_id']]+[c['evidence_id'] for c in (matches or rows)],'value':'AMBIGUOUS' if matches else 'NO_MATCH'}
def verify(case,output):
 expected=select(case)
 if type(output) is not dict or set(output)!=set(expected):return False
 if 'evidence' not in expected:return output==expected
 ev=output['evidence']
 return (type(ev) is list and all(type(x) is str for x in ev) and len(ev)==len(expected['evidence']) and set(ev)==set(expected['evidence']) and
         all(output[k]==expected[k] for k in expected if k!='evidence'))
