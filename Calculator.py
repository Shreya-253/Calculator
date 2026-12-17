import math 

def need_nonzero(b,what="can not be zero"):
    if b==0:
       raise ZeroDivisionError(what)
def required_int(x,name="value"):
    if x!=int(x):
       raise ValueError(f"{name}: must be whole number")
    return int(x)
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    need_nonzero(b)
    return a/b
def floor_div(a,b):
    need_nonzero(b)
    return a//b
def power(a,b):
    return a**b

def root(a,b):
    need_nonzero(b,"root can not be zero")
    if a<0 and required_int(b)%2==1:
        return -((-a)**(1/b))
    return math.pow(a,1/b)
def log_base(a,b):
    return math.log(a,b)
def lcm(a,b):
    return math.lcm(required_int(a),required_int(b))
def gcd(a,b):
    return math.gcd(required_int(a),required_int(b))
def percentage(a,b):
    return a/100*b
def permutation(a,b):
    return math.perm(required_int(a),required_int(b))
def combination(a,b):
    return math.comb(required_int(a),required_int(b))
def fact(a):
    if a<0:
        raise ValueError("need to be non zero for the factorial calculation")
    return math.factorial(required_int(a))
def normal_log(a):
    return math.log(a)
def exp(a):
    return math.exp(a)
def sin(a):
    return math.sin(math.radians(a))
def cos(a):
    return math.cos(math.radians(a))
def tan(a):
    return math.tan(math.radians(a))
def sinh(a):
    return math.sinh(a)
def cosh(a):
    return math.cosh(a)
def tanh(a):
    return math.tanh(a)
def fibo(a):
    n=required_int(a)
    if n<0:
        raise ValueError("fibonacci can not be negative")
    x,y=0,1
    for _ in range (n):
        x,y=y,x+y
    return x 




    
