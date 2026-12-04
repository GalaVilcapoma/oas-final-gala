import http from 'k6/http';
import { check, sleep } from 'k6';
export const options={duration:'3m',vus:10,thresholds:{http_req_failed:['rate<0.05'],http_req_duration:['p(95)<1500']}};
const base=__ENV.BASE_URL||'http://localhost:8080';
export default function(){const r=http.get(`${base}/api/pedidos`);check(r,{'pedidos responde':x=>x.status===200});sleep(1);}
