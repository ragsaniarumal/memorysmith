from pathlib import Path
import streamlit as st
from memorysmith.locomo import load_locomo,flatten_conversation
from memorysmith.memory import SelectiveMemory
from memorysmith.retrieval import TfidfRetriever

st.set_page_config(page_title="MemorySmith",layout="wide")
st.title("MemorySmith")
st.caption("Inspect what a fixed-budget conversational memory retains and retrieves.")

data=Path(st.sidebar.text_input("LoCoMo JSON","data/locomo10.json"))
budget=st.sidebar.slider("Memory budget",10,150,50,5)
k=st.sidebar.slider("Retrieved memories",1,10,5)

if not data.exists():
    st.info("Download LoCoMo first or point this page to a compatible JSON file.")
    st.stop()

dataset=load_locomo(data)
idx=st.sidebar.number_input("Conversation index",0,max(len(dataset)-1,0),0)
sample=dataset[int(idx)]
turns=flatten_conversation(sample)
memory=SelectiveMemory(budget).ingest_all(turns).retained()
retriever=TfidfRetriever(memory)

st.metric("Conversation turns",len(turns))
st.metric("Retained memories",len(memory))

query=st.text_input("Ask what should be recalled","What did they say about their plans?")
if query:
    results=retriever.search(query,k)
    for rank,item in enumerate(results,1):
        st.subheader(f"{rank}. {item['speaker']} · {item['dia_id']}")
        st.caption(f"Session {item['session']} · score {item['_score']:.3f}")
        st.write(item["text"])

with st.expander("Retained memory IDs"):
    st.write([x["dia_id"] for x in memory])
