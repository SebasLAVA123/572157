from flask import Flask, redirect, url_for, session, request, render_template
from database import get_next_question, get_quises, init_database, get_bicho_profiles, get_profiles_from_db
from random import shuffle

app = Flask(__name__)
app.config['SECRET_KEY'] = 'NoTieneClave'

# Initialize the database with tables and symptom-focused questions
init_database()


def start_quiz(quiz_id):
    # Convertimos explicitamente a int (para mantener la integridad del dato acorde a la DB)
    session['quiz'] = int(quiz_id)
    session['prev_question'] = 0
    session['correctas'] = 0
    session['totales'] = 0
    session['answers'] = []
    # Store the quiz name to know which profiles to use in results
    quises = get_quises()
    for q in quises:
        if q[0] == int(quiz_id):
            session['quiz_name'] = q[1]
            break


def end_quiz():
    session.clear()

def check_answer():
    resp_usuario = request.form.get('ans_text')
    resp_correcta = session.get('last_correct')

    if resp_usuario:
        session['totales'] += 1
        # Save the user's answer for bug identification
        session.setdefault('answers', []).append(resp_usuario)
        if resp_usuario == str(resp_correcta):
            session['correctas'] += 1

def calc_stats(total, correct):
    if total:
        return round((correct / total) * 100, 2)
    return 0


def index():
    if request.method == 'GET':
        end_quiz()
        quises_list = get_quises()
        return render_template('index.html', quises=quises_list)
    else:
        quiz_id = request.form.get('quiz')
        if quiz_id:
            start_quiz(quiz_id)
            return redirect(url_for('test'))
        return redirect(url_for('index'))


def test():
    # si no hay un quiz activo en la session, regresa al index
    if 'quiz' not in session or 'prev_question' not in session:
        return redirect(url_for('index'))

    if request.method == 'POST':
        check_answer()

    result = get_next_question(session['prev_question'], session['quiz'])

    if result is None or result == 0:
        return redirect(url_for('result'))
    
    session['prev_question'] = result[0]
    session['last_correct'] = result[2]

    respuestas = list(result[2:6])
    shuffle(respuestas)

    print(session.get('totales', 'correctas'))
    return render_template('test.html', pregunta=result[1], opciones=respuestas)
    


def result():
    if 'totales' not in session:
        return redirect(url_for('index'))
    
    total = session.get('totales', 0)
    correct = session.get('correctas', 0)
    incorrect = total - correct
    percent = calc_stats(total, correct)
    
    # Get user answers from the session
    answers = session.get('answers', [])
    
    # Determine which profiles to use based on the quiz name
    quiz_name = session.get('quiz_name', '')
    if 'insectos' in quiz_name.lower():
        # Dead insect quiz - use profiles from the database
        profiles = get_profiles_from_db()
    else:
        # Bite symptom quiz - use hardcoded symptom profiles
        profiles = get_bicho_profiles()
    
    # Find the matching bicho profile based on the user's answers
    bicho_name = 'Desconocido'
    if answers:
        best_match = None
        best_count = 0
        
        for profile in profiles:
            # Count how many of the user's answers match this profile's traits
            profile_traits = [t.lower() for t in profile['traits']]
            match_count = 0
            for ans in answers:
                if ans.lower() in profile_traits:
                    match_count += 1
            
            if match_count > best_count:
                best_count = match_count
                best_match = profile
        
        if best_match and best_count > 0:
            bicho_name = best_match['name']

    return render_template('result.html',
                            totales=total,
                            correctas=correct,
                            incorrectas=incorrect,
                            porcentaje=percent,
                            bicho_name=bicho_name,
                            answers=answers)


# Configuración de Rutas
app.add_url_rule('/', 'index', index, methods=['GET', 'POST'])
app.add_url_rule('/test', 'test', test, methods=['GET', 'POST'])
app.add_url_rule('/result', 'result', result)

if __name__ == "__main__":
    app.run(debug=True)
