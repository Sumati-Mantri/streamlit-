import os
from langchain_community.llms import Ollama 
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


#Prompt framework
prompt=ChatPromptTemplate.from_messages(
    [
        ("system",'You are helpful assistant. please respond to the question asked.'),
        ("user","Question:{question}")
    ]
)

#streamlit framework
st.title('MY BOT')
input_text=st.text_input('What question do you have in mind ?')

#lets create llm chain system
llm= Ollama(model="gemma2:2b")
output_parcer=StrOutputParser()
chain = prompt | llm | output_parcer


if input_text:
    st.write(chain.invoke({"question":input_text}))
