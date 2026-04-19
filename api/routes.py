from api.server import app

@app.route("/status")
def status():

    return {"status": "online"}

