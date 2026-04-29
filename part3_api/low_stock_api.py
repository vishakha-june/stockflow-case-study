from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/api/companies/<int:company_id>/alerts/low-stock')
def low_stock(company_id):
    return jsonify({"alerts": [], "total_alerts": 0})

if __name__ == "__main__":
    app.run(debug=True)
