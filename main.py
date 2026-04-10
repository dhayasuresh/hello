from flask import Flask
app=Flask(__name__)
@app.route('/')

def matrix():
    a=[[1,2],[3,4]]
    b=[[5,6],[7,8]]
    res=[[0,0],[0,0]]

    for i in range(2):
        for j in range(2):
            for k in range(2):
                res[i][j]+=a[i][k]*b[k][j]

    return str(res)
app.run()
