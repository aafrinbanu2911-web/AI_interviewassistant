import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI_interviewassistant")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Aafrin Banu")
role=st.selectbox("job role",["python developer","java developer","data analyst","full stack developer"])
key=st.secrets("groq_api_key")
client= Groq(api_key=key)
prompt= "Generate 5 interview questionm for the role of" + role
if st.button("Generate response"):
 response =  client.chat.completions.create(
  model="openai-gpt-oss-120b",
  messages= [ { "role":"system","content":"You are 10 experienced Technical interviewer"},
              { "role":"user","content":"prompt"}]
  temperature=0.7)
  output = response.choices[0].message.content
st.write(output)  
