from flask import Flask, render_template_string
import redis
import os

app = Flask(__name__)

redis_host = os.getenv('REDIS_HOST', 'redis')
redis_port = int(os.getenv('REDIS_PORT', 6379))
redis_client = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Счетчик посещений V2.0.0</title>
</head>
<body>
    <div>
        <div>{{ count }}</div>
        <div style="color:red">Количество посещений v2.0.0</div>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    try:
        count = redis_client.incr('visits')
        return render_template_string(HTML_TEMPLATE, count=count)
    except Exception as e:
        return f"Ошибка подключения к Redis: {str(e)}", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)