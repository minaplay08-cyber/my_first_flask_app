# app.py
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
<!DOCTYPE html>
<html>
<head>
<title>Мой первый сервер</title>
<style>
body {
font-family: Arial, sans-serif;
text-align: center;
margin-top: 50px;
background: linear-gradient(135deg, #667eea, #764ba2);
color: white;
}
h1 { font-size: 48px; }
.info { background: rgba(255,255,255,0.2); padding: 20px; border-radius: 10px; display: inline-block; }
</style>
</head>
<body>
<h1>🚀 Мой первый сервер на Flask!</h1>
<div class="info">
<p>🎉 Поздравляю! Сервер работает!</p>
<p>⏰ Текущее время: <span id="time"></span></p>
</div>
<script>
document.getElementById('time').textContent = new Date().toLocaleString('ru-RU');
</script>
</body>
</html>
'''

@app.route('/about')
def about():
    return '''
<!DOCTYPE html>
<html>
<head>
<title>О себе</title>
<style>
body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
h1 { color: #667eea; }
p { font-size: 18px; }
a { color: #667eea; font-size: 18px; }
</style>
</head>
<body>
<h1>👤 О себе</h1>
<p><strong>Имя:</strong> minaplay08-cyber</p>
<p><strong>Группа:</strong> ПИН-231</p>
<p><strong>Где учусь:</strong> Колледж</p>
<p><strong>Почему выбрал IT:</strong> Хочу создавать приложения</p>
<a href="/">← На главную</a>
</body>
</html>
'''

@app.route('/contacts')
def contacts():
    return '''
<!DOCTYPE html>
<html>
<head>
<title>Контакты</title>
<style>
body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
h1 { color: #667eea; }
p { font-size: 18px; }
a { color: #667eea; font-size: 18px; }
</style>
</head>
<body>
<h1>📧 Контакты</h1>
<p><strong>Email:</strong> minaplay08@example.com</p>
<p><strong>Telegram:</strong> @minaplay08</p>
<p><strong>GitHub:</strong> github.com/minaplay08-cyber</p>
<a href="/">← На главную</a>
</body>
</html>
'''

if __name__ == '__main__':
    app.run(debug=True)