"""Run the experiments a Grade 10 student would actually do by clicking,
and record what they would SEE. Every number here must be reproducible by
hand in the browser."""
import json
from playwright.sync_api import sync_playwright

def run_to_end(pg, cap=200):
    pg.click("#run")
    for _ in range(cap):
        pg.wait_for_timeout(1000)
        if not pg.evaluate("()=>running"): break
    return pg.evaluate("""()=>({
      human:+document.getElementById('degA').innerText.replace(/[^\\d.]/g,''),
      grown:+document.getElementById('degB').innerText.replace(/[^\\d.]/g,''),
      wasteH:document.getElementById('wA').innerText,
      wasteG:document.getElementById('wB').innerText,
      rounds:gen, verdict:document.getElementById('verd').innerText})""")

with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1440,"height":1000})
    pg.goto("file:///home/user/fix/tool.html",wait_until="load")
    pg.wait_for_timeout(2500)

    out={}
    # EXPERIMENT 1: chip position, material held fixed
    exp1=[]
    for pos,label in [("centre","Centre"),("off","Off centre"),
                      ("edge","At the edge"),("two","Two chips")]:
        pg.select_option("#layout",pos); pg.wait_for_timeout(300)
        pg.select_option("#preset","steel_thin"); pg.wait_for_timeout(1500)
        r=run_to_end(pg); r["pos"]=label
        r["gain"]=round((r["human"]-r["grown"])/r["human"]*100,1)
        exp1.append(r)
    out["exp1_position"]=exp1

    # EXPERIMENT 2: material, chip held at centre
    exp2=[]
    for mat,label in [("al_still","Al 1mm still air"),("al_forced","Al 1mm fan"),
                      ("al_thin","Al 0.3mm fan"),("steel","Steel 0.5mm"),
                      ("steel_thin","Steel 0.3mm strong fan")]:
        pg.select_option("#layout","centre"); pg.wait_for_timeout(300)
        pg.select_option("#preset",mat); pg.wait_for_timeout(1500)
        r=run_to_end(pg); r["mat"]=label
        r["gain"]=round((r["human"]-r["grown"])/r["human"]*100,1)
        r["reach"]=pg.evaluate("()=>document.getElementById('sayMat').innerText")
        exp2.append(r)
    out["exp2_material"]=exp2
    b.close()

print(json.dumps(out,indent=1))
