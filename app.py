import numpy as np
import pandas as pd
import streamlit as st
from strategy import best_strategies, TYRES

st.set_page_config(page_title="Race Strategy Lab", page_icon="🏎️", layout="wide")
st.title("🏎️ Race Strategy Lab")
st.caption("An educational strategy simulator — not real F1 telemetry, team data or a race prediction.")
with st.sidebar:
    st.header("Race assumptions")
    laps=st.slider("Race distance (laps)",30,78,57)
    pit=st.slider("Pit-lane time loss (seconds)",15.0,35.0,22.0,0.5)
    min_stint=st.slider("Minimum stint length",5,15,8)
    stops=st.selectbox("Maximum number of stops",[1,2],index=1)
    sc=st.toggle("Model a safety-car pit window",value=False)
    sc_loss=st.slider("Pit loss under safety car (seconds)",5.0,25.0,12.0)
plans=best_strategies(laps,max_stops=stops,min_stint=min_stint,top=10,pit_loss=pit,safety_car=sc,safety_car_pit_loss=sc_loss)
if not plans:
    st.warning("No feasible strategy with these constraints. Reduce the minimum stint length.")
else:
    best_s,best=plans[0]
    a,b,c=st.columns(3); a.metric("Fastest modelled plan",f"{best_s/60:.2f} min"); b.metric("Pit stops",len(best)-1); c.metric("Tyre compounds",len({x for x,_ in best}))
    st.subheader("Strategy ranking")
    table=pd.DataFrame([{"Rank":i+1,"Plan":" → ".join(f"{compound.title()} ({n} laps)" for compound,n in plan),"Modelled time (min)":round(sec/60,3),"Gap to fastest (s)":round(sec-best_s,2)} for i,(sec,plan) in enumerate(plans)])
    st.dataframe(table,use_container_width=True,hide_index=True)
    st.subheader("Tyre degradation assumptions")
    st.dataframe(pd.DataFrame([{"Compound":k.title(),"Initial pace offset (s/lap)":v[0],"Wear added per tyre-age lap (s)":v[1]} for k,v in TYRES.items()]),hide_index=True)
    st.subheader("Illustrative lap-time trace")
    chosen=st.selectbox("Plan to inspect",["Fastest"]+[f"Rank {i+1}" for i in range(len(plans))])
    idx=0 if chosen=="Fastest" else int(chosen.split()[1])-1
    trace=[]
    lap=1
    for compound,n in plans[idx][1]:
        offset,wear=TYRES[compound]
        for age in range(n):
            trace.append({"Lap":lap,"Modelled lap time (s)":90+offset+wear*age,"Compound":compound.title()}); lap+=1
    st.line_chart(pd.DataFrame(trace).set_index("Lap")["Modelled lap time (s)"])
st.info("The simulator uses invented pace and wear coefficients. It omits fuel, weather, traffic, overtaking, tyre warm-up, track evolution, regulations and real safety-car timing. A safety-car toggle only changes assumed pit loss.")
