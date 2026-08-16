import sqlite3,csv,io,json
from pathlib import Path
from datetime import datetime,timezone
from fastapi import FastAPI,HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel,Field
def now():return datetime.now(timezone.utc).isoformat()
app=FastAPI(title='Data Quality Governance Hub');Path('data').mkdir(exist_ok=True);db=sqlite3.connect('data/quality.sqlite',check_same_thread=False);db.row_factory=sqlite3.Row;db.execute('PRAGMA journal_mode=WAL');db.executescript("""CREATE TABLE IF NOT EXISTS datasets(id INTEGER PRIMARY KEY,name TEXT,rows_count INTEGER,columns_count INTEGER,quality_score REAL,created_at TEXT);CREATE TABLE IF NOT EXISTS quality_issues(id INTEGER PRIMARY KEY,dataset_id INTEGER,column_name TEXT,issue_type TEXT,severity TEXT,status TEXT,details TEXT,created_at TEXT);CREATE TABLE IF NOT EXISTS checks(id INTEGER PRIMARY KEY,name TEXT,column_name TEXT,rule TEXT,severity TEXT,active INTEGER DEFAULT 1);CREATE TABLE IF NOT EXISTS audit_events(id INTEGER PRIMARY KEY,action TEXT,entity_id INTEGER,metadata TEXT,created_at TEXT);""");db.commit()
if not db.execute('SELECT 1 FROM checks').fetchone():db.execute('INSERT INTO checks(name,column_name,rule,severity) VALUES (?,?,?,?)',('Email format','email','contains @','medium'));db.execute('INSERT INTO checks(name,column_name,rule,severity) VALUES (?,?,?,?)',('Amount nonnegative','amount','numeric >= 0','high'));db.commit()
class Dataset(BaseModel):name:str=Field(min_length=2);csv_text:str
class IssueUpdate(BaseModel):status:str
@app.get('/health')
def health():return {'status':'ok','service':'data-quality-governance-hub','lan_ready':True}
@app.get('/api/dashboard')
def dashboard():return {'datasets':[dict(x) for x in db.execute('SELECT * FROM datasets ORDER BY id DESC')],'issues':[dict(x) for x in db.execute('SELECT * FROM quality_issues ORDER BY id DESC')],'checks':[dict(x) for x in db.execute('SELECT * FROM checks')],'audit':[dict(x) for x in db.execute('SELECT * FROM audit_events ORDER BY id DESC')]}
@app.post('/api/datasets',status_code=201)
def dataset(p:Dataset):
 rows=list(csv.DictReader(io.StringIO(p.csv_text)));fields=list(rows[0].keys()) if rows else [];bad=[]
 for i,row in enumerate(rows,1):
  if 'email' in row and '@' not in row.get('email',''):bad.append(('email','invalid email','medium',i))
  if 'amount' in row:
   try:
    if float(row['amount'])<0:bad.append(('amount','negative amount','high',i))
   except ValueError:bad.append(('amount','not numeric','high',i))
 score=round(100*(1-len(bad)/max(1,len(rows))),2);cur=db.execute('INSERT INTO datasets(name,rows_count,columns_count,quality_score,created_at) VALUES (?,?,?,?,?)',(p.name,len(rows),len(fields),score,now()));did=cur.lastrowid
 for col,detail,severity,line in bad:db.execute('INSERT INTO quality_issues(dataset_id,column_name,issue_type,severity,status,details,created_at) VALUES (?,?,?,?,?,?,?)',(did,col,'validation',severity,'open',f'row {line}: {detail}',now()))
 db.execute('INSERT INTO audit_events(action,entity_id,metadata,created_at) VALUES (?,?,?,?)',('dataset.profiled',did,json.dumps({'issues':len(bad)}),now()));db.commit();return {'dataset_id':did,'rows':len(rows),'quality_score':score,'issues':len(bad)}
@app.patch('/api/issues/{issue_id}')
def issue(issue_id:int,p:IssueUpdate):
 if p.status not in {'open','resolved','accepted'}:raise HTTPException(422,'invalid status')
 db.execute('UPDATE quality_issues SET status=? WHERE id=?',(p.status,issue_id));db.commit();return {'id':issue_id,'status':p.status}
app.mount('/',StaticFiles(directory='public',html=True),name='public')
