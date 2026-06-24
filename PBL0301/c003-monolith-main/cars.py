from peewee import *
from flask import Flask, render_template, request, url_for, redirect

app = Flask(__name__)

global appType 
appType = 'Monolith'

database = SqliteDatabase('carsweb.db')

class BaseModel(Model):
     class Meta:
        database = database

class TBCars(BaseModel):
    carname = TextField()
    carbrand = TextField()
    carmodel = TextField()
    carprice = TextField()

def create_tables():
    with database:
        database.create_tables([TBCars])

@app.route('/')
def indeks():
    return render_template('index.html', appType=appType)

@app.route('/createcar')
def createcar():
    return render_template('createcar.html', appType=appType)

@app.route('/createcarsave',methods=['GET','POST'])
def createcarsave():
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']

    viewData = {
        "name" : fName,
        "brand" : fBrand,
        "model" : fModel,
        "price" : fPrice 
    }

    #simpan di DB
    car_simpan = TBCars.create(
        carname = fName,
        carbrand = fBrand,
        carmodel = fModel,
        carprice = fPrice
        )
    return redirect(url_for('readcar'))

@app.route('/readcar')
def readcar():
    rows = TBCars.select()
    return render_template('readcar.html', rows=rows, appType=appType)

@app.route('/deletecarsave', methods=['POST'])
def deletecarsave():
    car_id = request.form['carId']
    car_delete = TBCars.delete().where(TBCars.id == car_id)
    car_delete.execute()
    return redirect(url_for('readcar'))

@app.route('/deletecar/<int:car_id>', methods=['GET'])
def deletecar_form(car_id):
    car = TBCars.get_or_none(TBCars.id == car_id)
    if car:
        return render_template('deletecar.html', car=car, appType=appType)
    else:
        return "Data tidak ditemukan", 404

@app.route('/searchcar', methods=['GET', 'POST'])
def searchcar():
    if request.method == 'POST':
        keyword = request.form.get('keyword', '')
        rows = TBCars.select().where(
            (TBCars.carname.contains(keyword)) |
            (TBCars.carbrand.contains(keyword)) |
            (TBCars.carmodel.contains(keyword))
        )
        return render_template('searchcar.html', rows=rows, keyword=keyword, appType=appType)
    else:
        return render_template('searchcar.html', rows=None, keyword='', appType=appType)

@app.route('/help')
def help():
    return "ini halaman Helps"

@app.route('/updatecar/<int:car_id>', methods=['GET'])
def updatecar_form(car_id):
    car = TBCars.get_or_none(TBCars.id == car_id)
    if car:
        return render_template('updatecar.html', car=car, appType=appType)
    else:
        return "Data tidak ditemukan", 404
    
@app.route('/updatecarsave', methods=['POST'])
def updatecarsave():
    car_id = request.form['carId']
    fName = request.form['carName']
    fBrand = request.form['carBrand']
    fModel = request.form['carModel']
    fPrice = request.form['carPrice']
    
    query = TBCars.update(
        carname=fName,
        carbrand=fBrand,
        carmodel=fModel,
        carprice=fPrice
    ).where(TBCars.id == car_id)
    query.execute()
    
    return redirect(url_for('readcar'))


if __name__ == '__main__':
    create_tables()
    app.run(
        port =5010,
        host='0.0.0.0',
        debug = True
        )


