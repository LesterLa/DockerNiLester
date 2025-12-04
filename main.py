from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Waga na wa Megumin, koumasu gosuichi no mahou no tsukae de nishite bakuretsu mahou wa ayakusurishimono waga chikara miru ga ii. EXPLOSION!"}