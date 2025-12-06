from fastapi import FastAPI

app = FastAPI(title='AI Master Gateway')

@app.get('/')
def root():
    return {'message': 'System is running'}