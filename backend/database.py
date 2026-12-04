import sqlite3

def get_connection(): 
                return sqlite3.connect("consultas.db")  

def init_db():              
    conn = get_connection()             
    try:                                
            cursor = conn.cursor()
            cursor.execute("""CREATE TABLE IF NOT EXISTS consultas (id INTEGER PRIMARY KEY AUTOINCREMENT, consulta TEXT, resumen TEXT, nivel_urgencia TEXT, recomendacion TEXT, creado_en TEXT)""")
            conn.commit()
    finally:
            conn.close()

def guardar_consulta(consulta, resumen, nivel_urgencia, recomendacion, creado_en):            
        conn = get_connection()
        try:    
                cursor = conn.cursor()
                cursor.execute("INSERT INTO consultas (consulta, resumen, nivel_urgencia, recomendacion, creado_en) VALUES (?,?,?,?,?)",(consulta, resumen, nivel_urgencia, recomendacion, creado_en))
                conn.commit()
        finally:
                conn.close()

def obtener_ultimas_consultas(limite=5):               
        conn = get_connection()
        try:    
                cursor = conn.cursor()
                cursor.execute("SELECT id, consulta, resumen, nivel_urgencia, recomendacion, creado_en FROM consultas ORDER BY id DESC LIMIT ?",(limite,))
                return cursor.fetchall()
        finally:
                conn.close()