import os
from flask import Flask,jsonify,request
import psycopg
app=Flask(__name__)
def db(): return psycopg.connect(host=os.getenv('DB_HOST','db'),port=int(os.getenv('DB_PORT','5432')),dbname=os.getenv('DB_NAME','canete'),user=os.getenv('DB_USER','canete'),password=os.environ['DB_PASSWORD'],options='-c search_path='+os.getenv('DB_SCHEMA','usuarios_schema'))
def init():
 with db() as c:c.execute('CREATE SCHEMA IF NOT EXISTS usuarios_schema')
 with db() as c:c.execute('CREATE TABLE IF NOT EXISTS usuarios(id BIGSERIAL PRIMARY KEY,nombre TEXT NOT NULL,email TEXT UNIQUE NOT NULL,telefono TEXT,creado TIMESTAMPTZ DEFAULT now())')
@app.get('/health')
def health():
 try:
  with db() as c:c.execute('SELECT 1')
  return jsonify(status='ok')
 except Exception as e:return jsonify(error=str(e)),503
@app.get('/api/usuarios')
def listar():
 with db() as c:r=c.execute('SELECT id,nombre,email,telefono FROM usuarios ORDER BY id').fetchall()
 return jsonify([dict(zip(('id','nombre','email','telefono'),x)) for x in r])
@app.post('/api/usuarios')
def crear():
 d=request.get_json(silent=True) or {}
 if not d.get('nombre') or not d.get('email'):return jsonify(error='nombre y email obligatorios'),400
 try:
  with db() as c:r=c.execute('INSERT INTO usuarios(nombre,email,telefono) VALUES(%s,%s,%s) RETURNING id,nombre,email,telefono',(d['nombre'],d['email'],d.get('telefono'))).fetchone()
  return jsonify(dict(zip(('id','nombre','email','telefono'),r))),201
 except psycopg.errors.UniqueViolation:return jsonify(error='email duplicado'),409
if __name__=='__main__':
 import time
 for _ in range(30):
  try:init();break
  except Exception:time.sleep(2)
 app.run(host='0.0.0.0',port=int(os.getenv('PORT','5000')))


