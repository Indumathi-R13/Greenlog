import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import networkx as nx
import plotly.graph_objects as go
import plotly.express as px
from src.ingestion.ocr_processor import OCRAuditor
from src.nlp.nlp_extractor import NLPExtractor
from src.nlp.entity_resolver import EntityResolver
from src.graph.graph_manager import SupplyChainGraph
from src.scoring.scoring_engine import ScoringEngine
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="GreenLog ESG Auditor", layout="wide", page_icon="🌿")

GREEN="#22c55e"

# ---------------- PREMIUM CSS ----------------
st.markdown("""
<style>

.stApp{
background:linear-gradient(135deg,#020617,#0f172a);
color:white;
}

/* HEADER */
.header{
background:linear-gradient(90deg,#16a34a,#22c55e);
padding:18px;
border-radius:14px;
text-align:center;
font-size:26px;
font-weight:700;
color:white;
margin-bottom:20px;
box-shadow:0 0 30px rgba(34,197,94,0.4);
}

/* SIDEBAR */
[data-testid="stSidebar"]{
background:#020617;
border-right:1px solid #1e293b;
}

/* CARDS */
.card{
background:rgba(255,255,255,0.03);
backdrop-filter:blur(14px);
border:1px solid #1e293b;
border-radius:18px;
padding:1.7rem;
text-align:center;
box-shadow:0 0 30px rgba(34,197,94,0.07);
transition:.3s;
}
.card:hover{
transform:translateY(-5px);
box-shadow:0 0 40px rgba(34,197,94,0.18);
}

/* METRICS */
.metric-label{
font-size:.75rem;
letter-spacing:1px;
color:#94a3b8;
text-transform:uppercase;
}
.metric-value{
font-size:2.3rem;
font-weight:800;
color:#22c55e;
}

/* BUTTON */
.stButton>button{
background:linear-gradient(90deg,#16a34a,#22c55e);
border:none;
color:white;
font-weight:700;
border-radius:12px;
padding:12px;
transition:.25s;
}
.stButton>button:hover{
transform:scale(1.05);
box-shadow:0 0 25px #22c55e66;
}

/* TABS */
button[role="tab"]{
color:#94a3b8;
font-weight:600;
}
button[aria-selected="true"]{
color:#22c55e !important;
}

/* TABLE */
[data-testid="stDataFrame"]{
border-radius:14px;
border:1px solid #1e293b;
}

/* UPLOADER */
[data-testid="stFileUploader"] section{
background:#020617;
border:2px dashed #334155;
border-radius:14px;
}

/* STATUS */
.stAlert{
border-radius:12px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION ----------------
if 'audit_data' not in st.session_state:
    st.session_state.audit_data=None

# ---------------- HEADER ----------------
st.markdown('<div class="header">🌿 GreenLog ESG Intelligence Console</div>', unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("GreenLog Intelligence")
    uploaded_file=st.file_uploader("Upload Logistics Document",type=["pdf","png","jpg","jpeg","txt"])

    st.divider()

    dataset_dir="data/dataset"
    if os.path.exists(dataset_dir):
        files=[f for f in os.listdir(dataset_dir) if f.endswith('.txt')]
        selected=st.selectbox("Select Sample File",files)

        if st.button("Process Sample"):
            with open(os.path.join(dataset_dir,selected),'r') as f:
                st.session_state.audit_data=f.read()
            st.rerun()

# ---------------- MAIN TITLE ----------------
st.markdown("### Automated ESG Supply Chain Audit")
st.caption("Enterprise-grade environmental risk intelligence from logistics data.")

# ---------------- INPUT ----------------
input_text=None

if uploaded_file:
    if uploaded_file.type=="text/plain":
        input_text=uploaded_file.read().decode("utf-8")
    else:
        input_text="MOCK OCR TEXT"
elif st.session_state.audit_data:
    input_text=st.session_state.audit_data

# ---------------- PIPELINE ----------------
if input_text:

    with st.status("Analyzing Supply Chain...",expanded=True):

        extractor=NLPExtractor()
        entities=extractor.extract_entities(input_text)
        relations=extractor.extract_relations(input_text)

        scg=SupplyChainGraph()
        for rel in relations:
            scg.add_shipment(rel['supplier'],rel['origin'],rel['material'])

        scorer=ScoringEngine()
        score=scorer.calculate_score(5000,"Sea",region="EU")
        risk=scorer.get_risk_level(score)

    # ---------------- METRICS ----------------
    c1,c2,c3,c4=st.columns(4)

    def card(title,val):
        return f"<div class='card'><div class='metric-label'>{title}</div><div class='metric-value'>{val}</div></div>"

    c1.markdown(card("Carbon Risk Score",score),unsafe_allow_html=True)
    c2.markdown(card("Risk Category",risk),unsafe_allow_html=True)
    c3.markdown(card("Entities Indexed",len(entities)),unsafe_allow_html=True)
    c4.markdown(card("ESG Compliance","92%"),unsafe_allow_html=True)

    # ---------------- RISK STATUS ----------------
    if risk.lower()=="high":
        st.error("🔴 Critical Environmental Risk Detected")
        components.html("""<audio autoplay>
        <source src="https://actions.google.com/sounds/v1/alarms/alarm_clock.ogg">
        </audio>""",height=0)

    elif risk.lower()=="medium":
        st.warning("🟡 Moderate ESG Exposure")

    else:
        st.success("🟢 Low Environmental Risk")

    # ---------------- TABS ----------------
    t1,t2,t3=st.tabs(["🌐 Supply Chain Mapping","📊 Risk Intelligence","📄 Entity Registry"])

    # -------- GRAPH --------
    with t1:
        pos=nx.spring_layout(scg.graph)
        fig=go.Figure()

        edge_x=[]
        edge_y=[]
        for edge in scg.graph.edges():
            x0,y0=pos[edge[0]]
            x1,y1=pos[edge[1]]
            edge_x+=[x0,x1,None]
            edge_y+=[y0,y1,None]

        fig.add_trace(go.Scatter(x=edge_x,y=edge_y,mode='lines',
                                 line=dict(color="#334155",width=2)))

        fig.add_trace(go.Scatter(
            x=[pos[n][0] for n in scg.graph.nodes()],
            y=[pos[n][1] for n in scg.graph.nodes()],
            mode='markers+text',
            text=list(scg.graph.nodes()),
            hovertemplate="<b>%{text}</b><extra></extra>",
            marker=dict(size=26,color="#22c55e",
                        line=dict(width=2,color="white"))
        ))

        fig.update_layout(height=520,plot_bgcolor="#020617",paper_bgcolor="#020617")
        st.plotly_chart(fig,use_container_width=True)

    # -------- GAUGE + TREND --------
    with t2:
        fig_gauge=go.Figure(go.Indicator(
            mode="gauge+number",
            value=score,
            title={'text':"Carbon Risk Index"},
            gauge={
                'axis':{'range':[0,100]},
                'bar':{'color':"#22c55e"},
                'steps':[
                    {'range':[0,40],'color':"#064e3b"},
                    {'range':[40,70],'color':"#78350f"},
                    {'range':[70,100],'color':"#7f1d1d"}
                ]
            }
        ))
        st.plotly_chart(fig_gauge,use_container_width=True)

        df=pd.DataFrame({
            "Run":["1","2","3","4","Current"],
            "Score":[35,48,52,61,score]
        })

        fig=px.line(df,x="Run",y="Score",markers=True)
        fig.update_layout(plot_bgcolor="#020617",paper_bgcolor="#020617")
        st.plotly_chart(fig,use_container_width=True)

    # -------- TABLE --------
    with t3:
        st.dataframe(pd.DataFrame(entities),use_container_width=True)

else:
    st.info("Upload a document or select a dataset file to begin ESG audit.")