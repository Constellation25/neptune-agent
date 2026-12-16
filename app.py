from fastapi import FastAPI
app=FastAPI(title='neptune-agent')
@app.get('/api/health')
def h(): return {'status':'ok','node':'neptune-agent'}
