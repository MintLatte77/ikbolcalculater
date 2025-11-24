from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return 'IkbolCalculater'

@app.route('/testpara', methods=['GET'])
def testpara():
    para = request.args.get("nickname", default="", type=str)
    return f"Nickname : {para}"
