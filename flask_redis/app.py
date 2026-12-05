import time
import redis
from flask import Flask
import socket

app = Flask(__name__)
cache = redis.Redis(host='redis', port=6379)

def get_hit_count():
    retries = 5
    while True:
        try:
            return cache.incr('hits')
        except redis.exceptions.ConnectionError as exc:
            if retries == 0:
                raise exc
            retries -= 1
            time.sleep(0.5)


    return int(cache.get('hits') or 0)

@app.route('/')
def hello():
    count = get_hit_count()
    return 'Hello World! I have been seen {} times. My name is: {}'.format(count, socket.gethostname())
