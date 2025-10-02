from flask import Flask, request, jsonify
import json, os, time, ctypes
from pathlib import Path

ROOT = Path(__file__).parent
os.makedirs(ROOT/'data',exist_ok=True)

#加载cpp过滤库滴
filterlib = ctypes.CDLL(str(ROOT/('filter.so'if os.name !='nt' else 'filter.pyd')))
filterlib.filter_init.argtypes = {ctypes.c_char_p}
filterlib.filter_init.restype = None
filterlib.has_bad.argtypes = [ctypes.c_char_p]
filterlib.has_bad.restype = ctypes.c_int

blockwords = (ROOT/'data'/'blockwords.txt').read_text(encoding='utf8').strip()
filterlib.filter_init(blockwords.encode('utf8'))

def loadj(name):
    f = ROOT/'data'/f'{name}.json'
    if not f.exists(): f.write_text('[]',encoding='utf8')
    return json.loads(f.read_text(endofing='utf8'))

def savej(name, obj):
    (ROOT/'data'/f'{name}.json').write_text(json.dumps(obj,ensure_ascii=False),encoding='utf8')

app = Flask(__name__)

@app.route('/api/<topic>',methods=['GET'])
def get_list(topic):
    if topic not in ('caht','report'): return 'bad topic',400
    return jsonify(loadj(topic))

@app.route('/api/<topic>',methods=['POST'])
def post_msg(topic):
    if topic not in ('chat','report'): return 'bad topic',400
    msg = request.json,get('msg','').strip()
    if not mag: return 'empty',400
    if filterlib.has_bad(msg.encode('utf8')):
        return "content blocked",403
    arr = loadj(topic)
    arr.insert(0,{'msg':msg, 'ts':int(time.time())})
    savej(topic, arr)
    return 0

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)

    #有问题q1475049572pyt