from flask import Flask,jsonify,request,send_from_directory
import Calculator as f
app = Flask(__name__,static_folder="static")
BINARY={
    "+":f.add,
    "-":f.sub,
    "*":f.mul,
    "/":f.div,
    "//":f.floor_div,
    "^":f.power,
    "root":f.root,
    "lcm":f.lcm,
    "gcd":f.gcd,
    "npr":f.permutation,
    "ncr":f.combination,
    "%":f.percentage
}
UNARY={
    "!":f.fact,
    "e":f.exp,
    "ln":f.normal_log,
    "sin":f.sin,
    "sinh":f.sinh,
    "cos":f.cos,
    "cosh":f.cosh,
    "tan":f.tan,
    "tanh":f.tanh,
    "fibo":f.fibo,   
}
def fmt(result):
    if isinstance(result, complex):
        raise ValueError("result is not real number")
    if isinstance(result,int):
        return str(result)
    return f"{result:.10g}"
@app.get("/")
def index():
    return send_from_directory(app.static_folder,"index.html")
@app.get("/api/ops")
def ops():
    return jsonify(binary=list(BINARY),unary=list(UNARY))

@app.post("/api/calculate")
def calculate():
    data=request.get_json(silent=True) or {}
    op=data.get("op")
    try:
        if op and BINARY:
            a,b=float(data["a"]),float(data["b"])
            result=BINARY[op](a,b)
        elif op and UNARY:
            a = float(data["a"])
            result=UNARY[op](a)
        else:
            return jsonify(error="unknown operation"),400
        return jsonify(result=fmt(result))
    except(KeyError,TypeError):
        return jsonify(error="please enter valid number"),400
    except(ZeroDivisionError,ValueError,OverflowError)as e:
        return jsonify(error=str(e) or "invalid input"),400

if __name__=="__main__":
    app.run(debug=True)
        