from flask import Flask, jsonify

app = Flask(__name__)

coupons = [
    {"_id": 1, "code": "WELCOME10", "discount": 10},
    {"_id": 2, "code": "SPOOKY25", "discount": 25},
    {"_id": 3, "code": "VIP50", "discount": 50}
]


@app.get("/api/coupons")
def get_coupons():
    return jsonify(coupons)


@app.get("/api/coupons/count")
def get_coupon_count():
    return jsonify({"count": len(coupons)})


if __name__ == "__main__":
    app.run()