import os,platform
from flask import Flask,render_template,request,jsonify
from openpyxl import load_workbook
app=Flask(__name__)
XLSX_PATH=os.path.join(app.root_path,'books.xlsx')
@app.route('/')
def home():
    static_folder=os.path.join(app.root_path,'static')
    mp3_files=[]
    if os.path.exists(static_folder):
        mp3_files=sorted([f for f in os.listdir(static_folder) if f.lower().endswith('.mp3')])
    return render_template('info34.html',mp3_files=mp3_files)
@app.route('/books2')
def books():
    wb=load_workbook(XLSX_PATH,data_only=False)
    ws=wb.active
    rows=[[cell.value if cell.value is not None else '' for cell in row] for row in ws.iter_rows()]
    wb.close()
    return render_template('books2.html',rows=rows)
@app.route('/update_book',methods=['POST'])
def update_book():
    data=request.get_json(silent=True)
    if data is None: data=request.form
    row=data.get('row'); column=data.get('column'); value=data.get('value')
    if row is None or column is None:
        return jsonify({'success':False,'error':'Missing row or column'}),400
    try:
        row=int(row); column=int(column)
        wb=load_workbook(XLSX_PATH,data_only=False)
        ws=wb.active
        ws.cell(row=row+1,column=column+1).value=value
        wb.calculation.fullCalcOnLoad=True
        wb.calculation.forceFullCalc=True
        wb.save(XLSX_PATH); wb.close()
        return jsonify({'success':True})
    except Exception as e:
        return jsonify({'success':False,'error':str(e)}),500
if __name__=='__main__':
    current_os=platform.system()
    print(current_os)
    if "Windows" in current_os: os.startfile("http://127.0.0.1:5000")
    app.run(debug=True)