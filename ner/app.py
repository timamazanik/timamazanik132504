from flask import Flask,render_template,url_for,request
import re
import pandas as pd
import spacy
from spacy import displacy
import  ru_core_news_sm#en_core_web_sm#ru_core_web_sm
nlp = spacy.load('ru_core_news_sm') #en_core_web_sm

app = Flask(__name__)

@app.route('/')
def index():
	return render_template("index.html")

@app.route('/process',methods=["POST"])
def process():
	if request.method == 'POST':
		choice = request.form['taskoption']
		rawtext = request.form['rawtext']
		doc = nlp(rawtext)
		d = []
		for ent in doc.ents:
			d.append((ent.label_, ent.text))
			df = pd.DataFrame(d, columns=('named entity', 'output'))
			ORG_named_entity = df.loc[df['named entity'] == 'ORG']['output']
			PERSON_named_entity = df.loc[df['named entity'] == 'PERSON']['output']
			GPE_named_entity = df.loc[df['named entity'] == 'GPE']['output']
			MONEY_named_entity = df.loc[df['named entity'] == 'MONEY']['output']
			DATE_named_entity = df.loc[df['named entity'] == 'DATE']['output']
		if choice == 'organization':
			results = ORG_named_entity
			num_of_results = len(results)
			#sql_req = """SELECT * FROM public.Plane WHERE organization = %s"""
		elif choice == 'person':
			results = PERSON_named_entity
			num_of_results = len(results)
		elif choice == 'geopolitical':
			results = GPE_named_entity
			num_of_results = len(results)
			#sql_req = """SELECT * FROM public.Plane WHERE GEO = %s"""
			#sql_req = """SELECT * FROM public.Plane WHERE GEO = """ 
			#cur.execute(sql_req,[results])
		elif choice == 'money':
			results = MONEY_named_entity
			num_of_results = len(results)
		elif choice == 'date':
			results = DATE_named_entity
			num_of_results = len(results)
			#sql_req = """SELECT * FROM public.Plane WHERE PlaneDate = %s""" for reqest to sql
			#cur.execute(sql_req,[results]) add 
			#sql_req = """SELECT * FROM public.Plane WHERE PlaneDate = """ 
		
	
	return render_template("index.html",results=results,num_of_results = num_of_results) #,sql_req =sql_req


if __name__ == '__main__':
	app.run(host="0.0.0.0", debug=True)