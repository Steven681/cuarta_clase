from flask import Flask, render_template, request, redirect, url_for
import conexion as db

app = Flask(__name__)

@app.route('/')
def home():
    return redirect(url_for('index'))

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/sedes', methods=['GET', 'POST'])
def sedes():
    if request.method == 'POST':
        codsede = request.form['codsede']
        nombresede = request.form['nombresede']
        dirsede = request.form['dirsede']
        conn = db.create_connection('localhost', 'root', '', 'lenguaje2')
        if conn:
            cursor = conn.cursor()
            sql = "INSERT INTO sede (descripcion, direccion, IdCiudad) VALUES (%s, %s, %s)"
            try:
                cursor.execute(sql, (codsede, nombresede, dirsede))
                conn.commit()
                print("✅ Sede insertada")
            except Exception as e:
                print(f"❌ Error insertando sede: {e}")
            finally:
                cursor.close()
                conn.close()
        return redirect(url_for('listasedes'))
    return render_template('sedes.html')


@app.route('/listasedes')
def listasedes():
    conn = db.create_connection('localhost', 'root', '', 'lenguaje2')
    sedes = []
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT IdSede, descripcion, direccion FROM sede")
            rows = cursor.fetchall()
            for row in rows:
                sedes.append({'codsede': row[0], 'nombresede': row[1], 'dirsede': row[2]})
        except Exception as e:
            print(f"❌ Error consultando sedes: {e}")
        finally:
            cursor.close()
            conn.close()
    return render_template('listasedes.html', sedes=sedes)

@app.route('/editar/<int:codsede>', methods=['GET', 'POST'])
def editar(codsede):
    conn = db.create_connection('localhost', 'root', '', 'lenguaje2')
    if request.method == 'POST':
        nombresede = request.form['nombresede']
        dirsede = request.form['dirsede']
        cursor = conn.cursor()
        try:
            cursor.execute("UPDATE sede SET descripcion=%s, direccion=%s WHERE IdSede=%s",
                           (nombresede, dirsede, codsede))
            conn.commit()
        except Exception as e:
            print(f"❌ Error actualizando sede: {e}")
        finally:
            cursor.close()
            conn.close()
        return redirect(url_for('listasedes'))
    else:
        cursor = conn.cursor()
        cursor.execute("SELECT descripcion, direccion FROM sede WHERE IdSede=%s", (codsede,))
        sede = cursor.fetchone()
        cursor.close()
        conn.close()
        return render_template('editarsede.html', codsede=codsede, nombresede=sede[0], dirsede=sede[1])

@app.route('/eliminar/<int:codsede>')
def eliminar(codsede):
    conn = db.create_connection('localhost', 'root', '', 'lenguaje2')
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM sede WHERE IdSede=%s", (codsede,))
            conn.commit()
        except Exception as e:
            print(f"❌ Error eliminando sede: {e}")
        finally:
            cursor.close()
            conn.close()
    return redirect(url_for('listasedes'))

@app.route('/mision')
def mision():
    return render_template('mision.html')

@app.route('/vision')
def vision():
    return render_template('vision.html')

if __name__ == "__main__":
    app.run(debug=True)





