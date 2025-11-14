import pandas as pd
import feedparser
import streamlit as st

def feed():
	f=feedparser.parse('https://cvefeed.io/rssfeed/latest.xml')
	newData=[]
	for i in range(0,25):
		ent=[]
		ent.append(f.entries[i].title)
		ent.append(f.entries[i].description)
		ent.append(f.entries[i].link)
		newData.insert(0, ent)
	#ToDo: append newData to CSV
	return newData


st.title("Basic Vuln Dashboard")
st.header("Today's Report")
st.session_state["items"]=feed()
st.header("Table View")
st.table({"Items": st.session_state["items"]})