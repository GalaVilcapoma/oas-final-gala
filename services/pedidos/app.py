import os
from flask import Flask,jsonify,request
import psycopg,requests
from psycopg.types.json import Jsonb
app=Flask(__name__)
def db():return psycopg.connect(host=os.getenv('DB_HOST','db'),port=int(os.getenv('DB_PORT','5432')),dbname=os.getenv('DB_NAME','canete'),user=os.getenv('DB_USER','canete'),password=os.environ['DB_PASSWORD'],options='-c search_path='+os.getenv('DB_SCHEMA','pedidos_schema'))
def init():
 with db() as c:c.execute('CREATE SCHEMA IF NOT EXISTS pedidos_schema')
 with db() as c:c.execute('CREATE TABLE IF NOT EXISTS pedidos(id BIGSERIAL PRIMARY KEY,usuario_id BIGINT NOT NULL,items JSONB NOT NULL,total NUMERIC(10,2) NOT NULL,direccion TEXT NOT NULL,estado TEXT NOT NULL,pago_id BIGINT,creado TIMESTAMPTZ DEFAULT now())')
@app.get('/health')
def health():
 try:
  with db() as c:c.execute('SELECT 1')
  return jsonify(status='ok')
 except Exception as e:return jsonify(error=str(e)),503
@app.get('/api/pedidos')
def listar():
 with db() as c:r=c.execute('SELECT id,usuario_id,items,total,direccion,estado,pago_id FROM pedidos ORDER BY id DESC').fetchall()
 return jsonify([dict(zip(('id','usuario_id','items','total','direccion','estado','pago_id'),x)) for x in r])
@app.post('/api/pedidos')
def crear():
 d=request.get_json(silent=True) or {}
 try:
  uid=int(d['usuario_id']);items=d['items'];address=d['direccion'];total=round(sum(float(x['precio'])*int(x.get('cantidad',1)) for x in items),2)
  if not items or total<=0:raise ValueError()
 except (KeyError,ValueError,TypeError):return jsonify(error='usuario_id, items y direccion inválidos'),400
 try:
  u=requests.get(os.getenv('USUARIOS_URL','http://usuarios:5000')+'/api/usuarios',timeout=4);u.raise_for_status()
  if not any(int(x['id'])==uid for x in u.json()):return jsonify(error='usuario no encontrado'),404
 except requests.RequestException as e:return jsonify(error='validación falló',detail=str(e)),502
 with db() as c:oid=c.execute('INSERT INTO pedidos(usuario_id,items,total,direccion,estado) VALUES(%s,%s,%s,%s,\'pendiente\') RETURNING id',(uid,Jsonb(items),total,address)).fetchone()[0]
 try:
  p=requests.post(os.getenv('PAGOS_URL','http://pagos:5000')+'/api/pagos',json={'pedido_id':oid,'usuario_id':uid,'monto':total},timeout=8);p.raise_for_status();pay=p.json();state='confirmado' if pay['estado']=='autorizado' else 'rechazado'
  with db() as c:c.execute('UPDATE pedidos SET estado=%s,pago_id=%s WHERE id=%s',(state,pay['id'],oid))
  return jsonify(id=oid,usuario_id=uid,total=total,estado=state,pago=pay),201
 except (requests.RequestException,KeyError) as e:
  with db() as c:c.execute('UPDATE pedidos SET estado=\'error_pago\' WHERE id=%s',(oid,))
  return jsonify(id=oid,error='falló pago',detail=str(e)),502
if __name__=='__main__':
 import time
 for _ in range(30):
  try:init();break
  except Exception:time.sleep(2)
 app.run(host='0.0.0.0',port=int(os.getenv('PORT','5000')))


