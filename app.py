from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
API_KEY = "SxLW3WBeUM2gtXu8wgW1kEpH"
SECRET_KEY = "tAU5UkujeQtwtMvZ5DY8O7KPaIACPKho"

# 获取鉴权Token
def get_token():
    token_url = "https://aip.baidubce.com/oauth/2.0/token"
    data = {"grant_type":"client_credentials","client_id":API_KEY,"client_secret":SECRET_KEY}
    res = requests.post(token_url, data=data)
    return res.json()["access_token"]

# 调用百度通用翻译API（和页面接口地址一致）
def baidu_translate(content):
    token = get_token()
    api_url = "https://aip.baidubce.com/rpc/2.0/mt/texttrans/v1?access_token="+token
    post_json = {"q":content,"from":"zh","to":"en"}
    resp = requests.post(api_url, json=post_json)
    json_data = resp.json()
    return json_data["result"]["trans_result"][0]["dst"]

@app.route("/")
def index():
    return open("index.html","r",encoding="utf-8")

@app.route("/api/trans",methods=["POST"])
def trans_api():
    input_str = request.json.get("text")
    result_en = baidu_translate(input_str)
    return jsonify({"res":result_en})

if __name__ == "__main__":
    app.run(debug=True)