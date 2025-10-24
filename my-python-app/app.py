from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Python App</title>
        <style>
            body {{ 
                font-family: Arial, sans-serif; 
                text-align: center; 
                margin-top: 50px;
                background-color: #f0f8ff;
            }}
            .container {{
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
                display: inline-block;
            }}
            h1 {{ color: #333; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Hello from Docker Container!</h1>
            <p>This is a Python Flask application running in a Docker container</p>
            <p><strong>Container ID:</strong> {hostname}</p>
            <p><strong>Message:</strong> DevSecOps KT6 completed successfully! 🎉</p>
        </div>
    </body>
    </html>
    '''.format(hostname=os.getenv('HOSTNAME', 'unknown'))

@app.route('/health')
def health():
    return {'status': 'healthy', 'service': 'python-flask-app'}

@app.route('/info')
def info():
    return {
        'language': 'Python',
        'framework': 'Flask',
        'containerized': True,
        'message': 'This app is running in Docker!',
        'assignment': 'DevSecOps KT6 - Containerization'
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)