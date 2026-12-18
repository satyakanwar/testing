import subprocess, pickle, hashlib

AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
DB_PASSWORD = "SuperSecret123!"

def run(user_input):
    subprocess.call("ls " + user_input, shell=True)   # command injection
    return eval(user_input)                           # code injection

def load(data):
    return pickle.loads(data)                          # unsafe deserialization

def hash_pw(pw):
    return hashlib.md5(pw.encode()).hexdigest()        # weak hash
