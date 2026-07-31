import sqlite3
import os
DB = 'quises.sqlite3'
conn = None
cursor = None


def open():
    global conn, cursor
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute('PRAGMA foreign_keys=on')


def close():
    cursor.close()
    conn.close()


def execute_query(query):
    cursor.execute(query)
    conn.commit()


def create_tables():
    queries = [
        '''CREATE TABLE IF NOT EXISTS quiz (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL);''',

        '''CREATE TABLE IF NOT EXISTS question (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question_name TEXT NOT NULL,
            correct VARCHAR (100) NOT NULL,
            wrong1 VARCHAR (100) NOT NULL,
            wrong2 VARCHAR (100) NOT NULL,
            wrong3 VARCHAR (100) NOT NULL);''',

        '''CREATE TABLE IF NOT EXISTS quiz_content (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quiz_id INTEGER NOT NULL,
            question_id INTEGER NOT NULL,
            FOREIGN KEY (quiz_id) REFERENCES quiz(id) ON DELETE CASCADE,
            FOREIGN KEY (question_id) REFERENCES question (id) ON DELETE CASCADE);''',

        '''CREATE TABLE IF NOT EXISTS bicho_profile (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            traits TEXT NOT NULL);'''
    ]

    open()
    for q in queries:
        execute_query(q)
    close()


picadura = [
    ("¿La picadura produjo dolor intenso inmediato?", 'dolor intenso', 'picor leve', 'sin dolor', 'ardor leve'),
    ("¿La zona está muy inflamada y enrojecida?", 'inflamación y enrojecimiento', 'ligera rojez', 'sin enrojecimiento', 'moretón'),
    ("¿Aparecieron ampollas o vesículas en la zona?", 'ampollas', 'costra', 'erupción seca', 'raspadura'),
    ("¿La lesión tiene un punto oscuro en el centro parecido a un aguijón?", 'punto oscuro', 'mancha uniforme', 'línea', 'nada visible'),
    ("¿Tuviste fiebre, náuseas o mareos después de la picadura?", 'síntomas sistémicos', 'solo dolor local', 'solo picor', 'no tuve síntomas'),
    ("¿Notaste entumecimiento o pérdida de sensibilidad en la zona?", 'entumecimiento', 'hipersensibilidad', 'ninguno', 'ardor'),
    ("¿La piel alrededor desarrolló necrosis o úlcera con el tiempo?", 'necrosis', 'enrojecimiento', 'edema', 'ampolla'),
    ("¿El picor es intenso y empeora por la noche?", 'picor intenso nocturno', 'picor leve', 'sin picor', 'dolor más que picor'),
    ("¿Aparecieron múltiples picaduras agrupadas en una misma zona?", 'múltiples agrupadas', 'una sola', 'alineadas', 'aleatorias'),
    ("¿La hinchazón se extendió rápidamente por la zona?", 'hinchazón rápida', 'hinchazón local', 'sin hinchazón', 'leve'),
    ("¿La sensación fue similar a un pinchazo con marca central?", 'pinchazo con marca', 'rasguño', 'marcada hinchazón', 'nada particular'),
    ("¿La lesión empeoró durante varias horas tras la picadura?", 'empeora con horas', 'mejora con el tiempo', 'se mantiene igual', 'mejoró rápido')
]

insectos = [
    ("Al contar las patas del insecto, ¿tiene exactamente 8?", 'ocho patas', 'seis patas', 'cuatro patas', 'sin patas visibles'),
    ("Al contar las patas del insecto, ¿tiene muchas (más de 8)?", 'muchas patas', 'pocas patas', 'seis patas', 'sin patas'),
    ("Al observar el insecto, ¿su cuerpo está dividido en segmentos?", 'segmentado', 'liso y uniforme', 'cubierto de pelos', 'con caparazón duro'),
    ("El insecto, ¿tiene un aguijón visible?", 'aguijón', 'pinzas', 'dientes', 'ninguna de esas'),
    ("El insecto, ¿tiene alas?", 'alas', 'alas muy pequeñas', 'sin alas visibles', 'alas redondeadas'),
    ("El insecto, ¿tiene antenas visibles?", 'antenas', 'sin antenas', 'antenas muy cortas', 'con cuernos en vez de antenas'),
    ("El insecto, ¿tiene una cintura muy estrecha?", 'cintura estrecha', 'cintura ancha', 'sin cintura', 'cuerpo recto sin cintura'),
    ("El insecto, ¿tiene el cuerpo redondo?", 'cuerpo redondo', 'cuerpo plano', 'cuerpo cuadrado', 'cuerpo triangular'),
    ("El insecto, ¿tiene una probóscide (aguja para chupar)?", 'probóscide', 'mandíbulas', 'tenazas', 'ninguna de esas')
]

# Bicho profiles (same insects for both quizzes)
caracteristicas_bichos = [
    { 'name': 'Araña - Viuda/Arácnido', 'traits': ['ocho patas', 'arácnido', 'cuerpo en dos partes'] },
    { 'name': 'Araña - Reclusa', 'traits': ['ocho patas', 'color marrón', 'marca de violín'] },
    { 'name': 'Abeja/Avispa', 'traits': ['aguijón', 'alas', 'rayas amarillas'] },
    { 'name': 'Hormiga', 'traits': ['antenas', 'cintura estrecha', 'tres segmentos'] },
    { 'name': 'Mosquito', 'traits': ['alas', 'probóscide', 'cuerpo delgado'] },
    { 'name': 'Garrapata', 'traits': ['ocho patas', 'cuerpo redondo', 'sin alas'] },
    { 'name': 'Ciempiés', 'traits': ['muchas patas', 'segmentado', 'cuerpo alargado'] }
]


# ============== REUSABLE FUNCTIONS ==============

def create_quiz(name, questions):

    cursor.execute('INSERT INTO quiz (name) VALUES (?);', (name,))
    quiz_id = cursor.lastrowid
    question_ids = []
    for q in questions:
        cursor.execute('INSERT INTO question (question_name, correct, wrong1, wrong2, wrong3) VALUES (?, ?, ?, ?, ?);', q)
        question_ids.append(cursor.lastrowid)
    links = [(quiz_id, qid) for qid in question_ids]
    cursor.executemany('INSERT INTO quiz_content (quiz_id, question_id) VALUES (?, ?);', links)
    return quiz_id


def create_profiles(profiles):

    for p in profiles:
        traits_serial = '|'.join(p['traits'])
        cursor.execute('INSERT INTO bicho_profile (name, traits) VALUES (?, ?);', (p['name'], traits_serial))


def populate_database():
    open()
    create_quiz('Identificador de picaduras', picadura)
    create_quiz('Identificador de insectos', insectos)
    create_profiles(caracteristicas_bichos)
    conn.commit()
    close()
    print('Base de datos poblada con ambos cuestionarios.')


def get_bicho_profiles():
    return caracteristicas_bichos


def drop_tables():
    open()
    tables = ['quiz_content', 'quiz', 'question']
    for table in tables:
        execute_query(f'DROP TABLE IF EXISTS {table};')
    close()
    print('🥲')


def create_links():
    links = []
    link = input('Quieres crear un link? (1/0): ')

    while link.lower() == '1':
        quiz_id = int(input('ID del quiz: '))
        question_id = int(input('ID de la pregunta: '))

        links.append((quiz_id, question_id))
        link = input('Desea agregar otro link? (y/n): ')

    if links:
        query = '''INSERT INTO quiz_content (quiz_id, question_id) VALUES (?, ?)'''

        open()
        cursor.executemany(query, links)
        conn.commit()
        close()


def show_tables():
    tables = ['quiz_content', 'quiz', 'question']
    open()
    for table in tables:
        print(f'=== TABLA: {table.upper()} ===')
        try:
            cursor.execute(f'SELECT * FROM {table}')
            result = cursor.fetchall()

            for i in result:
                print(i)

        except sqlite3.DatabaseError as error:
            print('SE ENCONTRO EL SIGUIENTE ERROR:', error)

    close()


def fetch_data(sql, data=None):
    open()
    if data:
        cursor.execute(sql, data)
    else:
        cursor.execute(sql)
    result = cursor.fetchall()
    close()

    return result


def get_next_question(question_id=0, quiz_id=1):
    open()
    query = '''
        SELECT 
            quiz_content.id,
            question.question_name,
            question.correct,
            question.wrong1,
            question.wrong2,
            question.wrong3
        FROM quiz_content JOIN question
        ON quiz_content.question_id = question.id
        WHERE quiz_content.id > ?
        AND quiz_content.quiz_id = ?
        ORDER BY quiz_content.id
        LIMIT 1;'''
    cursor.execute(query, [question_id, quiz_id])
    result = cursor.fetchone()
    close()
    return result


def get_quises():
    open()
    cursor.execute('SELECT * FROM quiz order By id;')
    result = cursor.fetchall()
    close()
    unique = []
    seen = set()
    for row in result:
        name = row[1]
        if name not in seen:
            unique.append(row)
            seen.add(name)

    return unique


def get_patient_quiz_id():

    open()
    cursor.execute("SELECT id FROM quiz WHERE name = 'Identificador de insectos'")
    result = cursor.fetchone()
    close()
    if result:
        return result[0]
    return None


def get_profiles_from_db():
    
    open()
    cursor.execute("SELECT name, traits FROM bicho_profile")
    rows = cursor.fetchall()
    close()
    profiles = []
    for row in rows:
        traits = row[1].split('|')
        profiles.append({'name': row[0], 'traits': traits})
    return profiles

def add_question():
    open()
    cursor.executemany('''INSERT INTO question (question_name, correct, wrong1, wrong2, wrong3)
    VALUES (?, ?, ?, ?, ?);''', picadura + insectos)
    conn.commit()
    close()

def init_database():
    create_tables()
    
    open()
    # Check if the database already has data
    cursor.execute("SELECT COUNT(*) FROM quiz")
    quiz_count = cursor.fetchone()[0]
    
    if quiz_count == 0:
        populate_database()
    else:
        # Check if the insect quiz exists, add it if not
        cursor.execute("SELECT COUNT(*) FROM quiz WHERE name = 'Identificador de insectos'")
        insect_quiz_exists = cursor.fetchone()[0]
        if insect_quiz_exists == 0:
            create_quiz('Identificador de insectos', insectos)
            conn.commit()
            print('Cuestionario "Identificador de insectos" agregado.')
        else:
            print('Base de datos ya inicializada.')
    

    return



if __name__ == "__main__":
    # When run directly, recreate the DB from scratch
    if os.path.exists(DB):
        os.remove(DB)
    init_database()
    print('db created.')