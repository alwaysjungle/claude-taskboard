"""Fortuna Bay racing: derived performance, bars and Street Index from raw stats.
Implements Gate 3 (derived formulas, bars) and Gate 4 (SI). Design-level model.
Usage: python3 -I carcalc.py  (prints a self-test)"""
import math

RHO, CRR, G, DRIVER = 1.20, 0.012, 9.81, 80.0

# Body-type defaults: cog m, track m, wheelbase m, CdA m2, ClA m2 (+ = lift), yaw factor, zone HP avg, shift s, wake
BODY = {
 "kei":    dict(cog=0.55, track=1.30, wb=2.30, cda=0.62, cla=0.20, yaw=0.90, zhp=500, shift=0.30, wake=0.8),
 "hatch":  dict(cog=0.52, track=1.45, wb=2.50, cda=0.66, cla=0.16, yaw=0.95, zhp=750, shift=0.30, wake=0.9),
 "coupe":  dict(cog=0.48, track=1.48, wb=2.45, cda=0.64, cla=0.14, yaw=0.95, zhp=850, shift=0.28, wake=0.9),
 "sedan":  dict(cog=0.52, track=1.52, wb=2.70, cda=0.70, cla=0.12, yaw=1.05, zhp=1000, shift=0.28, wake=1.0),
 "gt":     dict(cog=0.47, track=1.56, wb=2.65, cda=0.66, cla=0.06, yaw=1.00, zhp=1000, shift=0.22, wake=1.0),
 "muscle": dict(cog=0.53, track=1.55, wb=2.75, cda=0.78, cla=0.18, yaw=1.08, zhp=1300, shift=0.35, wake=1.15),
 "exotic": dict(cog=0.42, track=1.62, wb=2.62, cda=0.62, cla=-0.20, yaw=0.88, zhp=900, shift=0.12, wake=0.85),
 "hyper":  dict(cog=0.38, track=1.68, wb=2.70, cda=0.58, cla=-0.60, yaw=0.85, zhp=950, shift=0.08, wake=0.8),
 "wagon":  dict(cog=0.55, track=1.52, wb=2.75, cda=0.74, cla=0.12, yaw=1.07, zhp=1050, shift=0.30, wake=1.1),
 "van":    dict(cog=0.72, track=1.60, wb=3.00, cda=1.15, cla=0.25, yaw=1.20, zhp=1700, shift=0.35, wake=1.4),
 "truck":  dict(cog=0.70, track=1.65, wb=3.30, cda=1.10, cla=0.22, yaw=1.22, zhp=1900, shift=0.40, wake=1.35),
 "kei_truck": dict(cog=0.68, track=1.30, wb=1.90, cda=0.72, cla=0.25, yaw=1.00, zhp=600, shift=0.30, wake=1.0),
}
LOSS = {"FF":0.13, "FR":0.15, "MR":0.14, "RR":0.14, "AWD":0.19}
YAW_LAYOUT = {"FF":1.04, "FR":1.0, "MR":0.88, "RR":0.94, "AWD":1.04}

def derived(c):
    b = dict(BODY[c["body"]])
    if c.get("year",2000) < 1975: b["cda"] *= 1.18   # period bodies: blunt, leaky, lifting
    b.update({k:v for k,v in c.items() if k in b})
    m = c["kg"] + DRIVER
    loss = c.get("loss", LOSS[c["layout"]])
    pw = c["hp"]*745.7*(1-loss)
    # top speed: drag-limited, solved by bisection
    lo, hi = 1.0, 150.0
    for _ in range(80):
        v=(lo+hi)/2
        if 0.5*RHO*b["cda"]*v**3 + CRR*m*G*v > pw: hi=v
        else: lo=v
    top = lo*3.6
    if c.get("limit"): top=min(top, c["limit"])
    vmax = top/3.6
    # tyre grip
    mu = c["mu"]; wf = (c["tw"]/225.0)**0.2
    lt = 1 - 0.3*(b["cog"]/b["track"] - 0.25)
    # traction share
    f = c["front"]/100.0
    share = {"FF": f-0.06, "FR": (1-f)+0.06, "MR": (1-f)+0.06, "RR": (1-f)+0.06, "AWD": 0.98}[c["layout"]]
    trac = mu*wf*1.05*G*m*share*c.get("tracf",1.0)
    peff = pw*c.get("flat",0.80)   # average fraction of peak power across the rev band
    def accel_time(v_target):
        v,t,dt,shifts=0.1,0.0,0.01,0
        gear_breaks=[k*vmax/ (c.get("gears",6)) for k in range(1,c.get("gears",6))]
        nb=0
        while v < v_target:
            if v >= vmax*0.995: return None
            F=min(trac, peff/max(v,0.5)) - 0.5*RHO*b["cda"]*v*v - CRR*m*G
            if F<=0: return None
            v+=F/m*dt; t+=dt
            if nb < len(gear_breaks) and v>gear_breaks[nb]*1.15: t+=b["shift"]; nb+=1
            if t>80: return None
        return t
    t100 = accel_time(100/3.6); t200 = accel_time(200/3.6)
    df150 = 0.5*RHO*(-b["cla"])*(150/3.6)**2
    latg = mu*wf*lt*(1+df150/(m*G))
    df100 = 0.5*RHO*(-b["cla"])*(100/3.6)**2
    brake = (100/3.6)**2/(2*G*1.1*mu*wf*(1+0.5*df100/(m*G)))*c.get("brakef",1.0)
    yaw = b["yaw"]*YAW_LAYOUT[c["layout"]]
    clamp=lambda x: max(0.0,min(10.0,x))
    speed_b = clamp(10*(top-120)/280)
    a1 = clamp(10*(16-t100)/13.8) if t100 else 0.0
    a2 = clamp(10*(40-t200)/34) if t200 else 0.0
    acc_b = clamp(0.7*a1+0.3*a2)
    grip_b = clamp(10*(latg-0.70)/0.90)
    brake_b = clamp(10*(48-brake)/22)
    bal = 1-abs(c["front"]-50)/15
    hand_b = clamp(10*(0.35*(1.25-yaw)/0.45 + 0.20*max(bal,0) + 0.20*(0.78-b["cog"])/0.40 + 0.25*grip_b/10) + c.get("hadj",0))
    zone = c.get("zone", b["zhp"]); q=c.get("q",5)
    tough_b = clamp(10*(0.7*(zone-400)/2000 + 0.3*(q-1)/9))
    S = 0.22*speed_b/10 + 0.26*acc_b/10 + 0.24*grip_b/10 + 0.12*brake_b/10 + 0.16*hand_b/10
    si = 100 + round(899*S)
    cls = "D" if si<400 else "C" if si<500 else "B" if si<600 else "A" if si<700 else "S" if si<800 else "X" if si<900 else "L"
    return dict(top=round(top), t100=round(t100,1) if t100 else None, t200=round(t200,1) if t200 else None,
                latg=round(latg,2), brake=round(brake,1), hpt=round(c["hp"]/m*1000),
                bars=[round(x,1) for x in (speed_b,acc_b,grip_b,brake_b,hand_b,tough_b)], si=si, cls=cls)

if __name__=="__main__":
    kaname=dict(body="coupe",layout="FR",hp=160,kg=1040,front=53,tw=195,mu=0.95,q=6)
    built=dict(body="coupe",layout="FR",hp=265,kg=1066,front=54,tw=225,mu=1.18,q=6,cda=0.66,cla=-0.36,flat=0.72)
    print(derived(kaname)); print(derived(built))
