from flask import Flask,request
app = Flask(__name__)

@app.route("/",methods=['POST'])
def index():
    data = request.get_json()
    print(data)
    source_currency = data['queryResult']['parameters']['unit-currency']['currency']
    amount = data['queryResult']['parameters']['unit-currency']['amount']
    target_currency =  data['queryResult']['parameters']['currency-name']
    print(source_currency)
    print(target_currency)
    print(amount)



if __name__ == "__main__":
  app.run(debug=True)
