#!/usr/bin/env python3
"""Calculate paper mass from sheet size, grammage and quantity."""
import argparse,json
def calculate(width,height,gsm,quantity):
    if min(width,height,gsm,quantity)<=0: raise ValueError("All inputs must be positive.")
    area=width*height/1_000_000; mass=area*gsm*quantity/1000
    return {"sheet_area_m2":area,"batch_mass_kg":mass,"mass_per_sheet_g":area*gsm}
def main():
    p=argparse.ArgumentParser(description="Paper batch weight calculator")
    for k,v in [("width",210),("height",297),("gsm",80),("quantity",500)]: p.add_argument("--"+k,type=float,default=v)
    p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    try:
        if a.self_test: assert abs(calculate(210,297,80,500)["batch_mass_kg"]-2.4948)<1e-8; print("Self-test passed."); return
        print(json.dumps(calculate(a.width,a.height,a.gsm,a.quantity),indent=2))
    except ValueError as e: p.error(str(e))
if __name__=="__main__": main()
