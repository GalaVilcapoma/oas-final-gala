import os,uuid
from flask import Flask,jsonify,request
import psycopg
app=Flask(__name__)
def db():return psycopg.connect(host=os.getenv('DB_HOST','db'),port=int(os.getenv('DB_PORT','5432')),dbname=os.getenv('DB_NAME','canete'),user=os.getenv('DB_USER','canete'),password=os.environ['DB_PASSWORD'],options='-c search_path='+os.getenv('DB_SCHEMA','pagos_schema'))
def init():
 with db() as c:c.execute('CREATE SCHEMA IF NOT EXISTS pagos_schema')
 with db() as c:c.execute('CREATE TABLE IF NOT EXISTS pagos(id BIGSERIAL PRIMARY KEY,pedido_id BIGINT NOT NULL,usuario_id BIGINT NOT NULL,monto NUMERIC(10,2) NOT NULL CHECK(monto>0),referencia TEXT UNIQUE NOT NULL,estado TEXT NOT NULL,creado TIMESTAMPTZ DEFAULT now())')
@app.get('/health')
def health():
 try:
  with db() as c:c.execute('SELECT 1')
  return jsonify(status='ok')
 except Exception as e:return jsonify(error=str(e)),503
@app.get('/api/pagos')
def listar():
 with db() as c:r=c.execute('SELECT id,pedido_id,usuario_id,monto,referencia,estado FROM pagos ORDER BY id DESC').fetchall()
 return jsonify([dict(zip(('id','pedido_id','usuario_id','monto','referencia','estado'),x)) for x in r])
@app.post('/api/pagos')
def crear():
 d=request.get_json(silent=True) or {}
 try:
  oid=int(d['pedido_id']);uid=int(d['usuario_id']);amount=float(d['monto'])
  if amount<=0:raise ValueError()
 except (KeyError,ValueError,TypeError):return jsonify(error='pedido_id, usuario_id y monto positivo obligatorios'),400
 with db() as c:r=c.execute('INSERT INTO pagos(pedido_id,usuario_id,monto,referencia,estado) VALUES(%s,%s,%s,%s,\'autorizado\') RETURNING id,pedido_id,usuario_id,monto,referencia,estado',(oid,uid,amount,'SIM-'+uuid.uuid4().hex[:12].upper())).fetchone()
 return jsonify(dict(zip(('id','pedido_id','usuario_id','monto','referencia','estado'),r))),201
if __name__=='__main__':
 import time
 for _ in range(30):
  try:init();break
  except Exception:time.sleep(2)
 app.run(host='0.0.0.0',port=int(os.getenv('PORT','5000')))


