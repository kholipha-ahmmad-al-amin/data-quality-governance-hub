from fastapi.testclient import TestClient
from app.main import app
c=TestClient(app)
def test_health():assert c.get('/health').json()['lan_ready']
def test_dataset_profile_creates_quality_issues():r=c.post('/api/datasets',json={'name':'Sales export','csv_text':'email,amount\ngood@example.com,100\nbad-email,-4\n'});assert r.status_code==201 and r.json()['issues']==2
def test_issue_resolve():d=c.get('/api/dashboard').json();assert c.patch(f"/api/issues/{d['issues'][0]['id']}",json={'status':'resolved'}).status_code==200
def test_static():assert c.get('/').status_code==200
