from flask import Flask, render_template, request, jsonify
import pandas as pd
import io
app=Flask(__name__)
app.config['MAX_CONTENT_LENGTH']=20*1024*1024
@app.route('/')
def home(): return render_template('index.html')
@app.post('/upload')
def upload():
    try:
        f=request.files['file']; name=f.filename.lower()
        if name.endswith('.csv'): df=pd.read_csv(f)
        elif name.endswith('.xlsx'): df=pd.read_excel(f)
        elif name.endswith('.json'): df=pd.read_json(f)
        else: return jsonify(error='Choose CSV, XLSX or JSON'),400
        return pack(df)
    except Exception as e: return jsonify(error=str(e)),400
def pack(df):
    if df.empty: return jsonify(error='Dataset is empty'),400
    if len(df)>50000: return jsonify(error='Maximum 50,000 rows in this version'),400
    df.columns=[str(c).strip() for c in df.columns]
    if not df.columns.is_unique: return jsonify(error='Column names must be unique'),400
    missing=int(df.isna().sum().sum()); duplicates=int(df.duplicated().sum())
    for c in df.select_dtypes(include=['object','string']).columns:
        s=df[c].astype('string').str.strip().replace('',pd.NA); n=pd.to_numeric(s,errors='coerce')
        if s.notna().sum() and n.notna().sum()==s.notna().sum() and not any(k in c.lower() for k in ['id','phone','zip','code']): df[c]=n
        else: df[c]=s
    return jsonify(rows=df.to_json(orient='records',date_format='iso'),columns=list(df.columns),numeric=list(df.select_dtypes(include='number').columns),missing=missing,duplicates=duplicates)

@app.post('/database')
def database():
    import os, re
    from sqlalchemy import create_engine, text
    d=request.get_json(); kind=d.get('kind'); table=d.get('table','')
    if kind not in ('mysql','sqlserver') or not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*',table): return jsonify(error='Invalid database or table name'),400
    url=os.environ.get('DASHGEN_'+kind.upper()+'_URL')
    if not url: return jsonify(error='Configure database URL in server environment first'),400
    engine=None
    try:
        engine=create_engine(url)
        query=f'SELECT TOP 50001 * FROM [{table}]' if kind=='sqlserver' else f'SELECT * FROM `{table}` LIMIT 50001'
        with engine.connect() as conn: df=pd.read_sql_query(text(query),conn)
        return pack(df)
    except Exception: return jsonify(error='Database connection or query failed. Check server configuration.'),400
    finally:
        if engine is not None: engine.dispose()
if __name__=='__main__': app.run(port=5000)
