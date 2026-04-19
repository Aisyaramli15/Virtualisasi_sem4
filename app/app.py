from flask import Flask
import redis

app = Flask(__name__)
cache = redis.Redis(host='redis', port=6379)

@app.route('/')
def hello():
    count = cache.incr('hits')
    return f'''
    <div style="text-align: center; margin-top: 50px;">
        <h1>Halo, ini tugas Praktikum Aisya!</h1>
        <p>Halaman ini telah dilihat <b>{count}</b> kali.</p>
    </div>
    '''

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)