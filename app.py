from flask import Flask, request, jsonify, session, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import traceback

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mysecret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = "Lax"
app.config['SESSION_COOKIE_SECURE'] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(50))
    prenom = db.Column(db.String(50))
    email = db.Column(db.String(80), unique=True)
    password = db.Column(db.String(128))
    role = db.Column(db.String(10))

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    nom = db.Column(db.String(50))
    prenom = db.Column(db.String(50))
    age = db.Column(db.Integer)
    sexe = db.Column(db.String(10))
    diabete = db.Column(db.Boolean, default=False)
    problemes_pulmonaires = db.Column(db.Boolean, default=False)
    autres_antecedents = db.Column(db.String(200))
    created_at = db.Column(db.String(40))
    doctor_id = db.Column(db.Integer, db.ForeignKey('user.id'))

class Symptom(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'))
    chest_pain = db.Column(db.Integer)
    breath_problems = db.Column(db.Integer)
    cold_sweat = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.String(40))

class RadioImage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'))
    ecg = db.Column(db.Integer)
    mri = db.Column(db.Integer)
    pulse_rate = db.Column(db.Integer)
    tcho = db.Column(db.Integer)
    fbs = db.Column(db.Integer)
    echographie = db.Column(db.String(100))
    created_at = db.Column(db.String(40))

class Diagnostic(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'))
    doctor_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    date = db.Column(db.String(40))
    symptome = db.Column(db.String(120))
    tcho = db.Column(db.Integer)
    result = db.Column(db.String(100))
    decision = db.Column(db.String(100))

with app.app_context():
    db.create_all()
    if not User.query.filter_by(email="admin@cardiocare.com").first():
        admin = User(
            nom="Admin", prenom="Master",
            email="admin@cardiocare.com",
            password=generate_password_hash("admin123"),
            role="admin"
        )
        db.session.add(admin)
        db.session.commit()

with app.app_context():
    db.create_all()
    
    # Migration : ajouter la colonne user_id si elle n'existe pas
    try:
        with db.engine.connect() as conn:
            result = conn.execute(db.text("PRAGMA table_info(patient)"))
            columns = [row[1] for row in result]
            
            if 'user_id' not in columns:
                print("Migration : Ajout de la colonne user_id à la table patient...")
                conn.execute(db.text("ALTER TABLE patient ADD COLUMN user_id INTEGER"))
                conn.commit()
                print("✓ Colonne user_id ajoutée avec succès")
    except Exception as e:
        print(f"Migration warning: {e}")
    
    # Créer admin si absent
    if not User.query.filter_by(email="admin@cardiocare.com").first():
        admin = User(
            nom="Admin", prenom="Master",
            email="admin@cardiocare.com",
            password=generate_password_hash("admin123"),
            role="admin"
        )
        db.session.add(admin)
        db.session.commit()

@app.errorhandler(Exception)
def handle_error(e):
    print("ERROR:", str(e))
    traceback.print_exc()
    return jsonify({'error': str(e)}), 500

@app.route('/')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('index.html')

@app.route('/login')
def login_page():
    if 'user_id' in session: return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login_page'))

@app.route('/login_api', methods=['POST'])
def api_login():
    try:
        data = request.json
        user = User.query.filter_by(email=data['email']).first()
        if not user or not check_password_hash(user.password, data['password']):
            return jsonify({'error':'Email ou mot de passe incorrect'}),401
        session['user_id'] = user.id
        session['user_role'] = user.role
        return jsonify({'message':'Connexion réussie','role':user.role})
    except Exception as e:
        print(f"Login error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/current_user')
def current_user_api():
    try:
        uid = session.get('user_id')
        if not uid: return jsonify({'user':None})
        user = User.query.get(uid)
        if not user: return jsonify({'user':None})
        return jsonify({'user':{'id':user.id,'nom':user.nom,'prenom':user.prenom,'email':user.email,'role':user.role}})
    except Exception as e:
        print(f"Current user error: {e}")
        return jsonify({'error': str(e)}), 500

# ADMIN ROUTES
@app.route('/users', methods=['GET'])
def list_users():
    try:
        if 'user_id' not in session or session.get('user_role')!="admin":
            return jsonify({'error': 'Non autorisé'}), 403
        users = User.query.filter(User.role != "admin").all()
        result = []
        for u in users:
            has_record = Patient.query.filter_by(user_id=u.id).first() is not None
            result.append({
                'id':u.id,'nom':u.nom,'prenom':u.prenom,'email':u.email,'role':u.role,'has_medical_record':has_record
            })
        return jsonify(result)
    except Exception as e:
        print(f"List users error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/users', methods=['POST'])
def add_user():
    try:
        if 'user_id' not in session or session.get('user_role')!="admin":
            return jsonify({'error':'Non autorisé'}),403
        data = request.json
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error':'Email déjà utilisé'}),400
        user = User(
            nom=data['nom'], prenom=data['prenom'],
            email=data['email'],
            password=generate_password_hash(data['password']),
            role=data['role'])
        db.session.add(user); db.session.commit()
        return jsonify({'message': 'Utilisateur ajouté'})
    except Exception as e:
        print(f"Add user error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/users/<int:id>', methods=['PUT'])
def edit_user(id):
    try:
        if 'user_id' not in session or session.get('user_role') != "admin":
            return jsonify({'error': 'Non autorisé'}), 403
        data = request.json
        user = User.query.get(id)
        if not user or user.role == "admin":
            return jsonify({'error':'Utilisateur non trouvé'}),404
        user.nom = data.get('nom', user.nom)
        user.prenom = data.get('prenom', user.prenom)
        user.email = data.get('email', user.email)
        if data.get('password'): user.password = generate_password_hash(data['password'])
        user.role = data.get('role', user.role)
        db.session.commit()
        return jsonify({'message':'Utilisateur modifié'})
    except Exception as e:
        print(f"Edit user error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    try:
        if 'user_id' not in session or session.get('user_role') != "admin":
            return jsonify({'error': 'Non autorisé'}), 403
        user = User.query.get(id)
        if not user or user.role == "admin":
            return jsonify({'error':'Utilisateur non trouvé'}),404
        patient = Patient.query.filter_by(user_id=id).first()
        if patient:
            Symptom.query.filter_by(patient_id=patient.id).delete()
            RadioImage.query.filter_by(patient_id=patient.id).delete()
            Diagnostic.query.filter_by(patient_id=patient.id).delete()
            db.session.delete(patient)
        db.session.delete(user); db.session.commit()
        return jsonify({'message': 'Utilisateur supprimé'})
    except Exception as e:
        print(f"Delete user error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/create_medical_record/<int:user_id>', methods=['POST'])
def create_medical_record(user_id):
    try:
        if 'user_id' not in session or session.get('user_role') not in ["admin", "doctor"]:
            return jsonify({'error': 'Non autorisé'}), 403
        
        user = User.query.get(user_id)
        if not user or user.role != "patient":
            return jsonify({'error': 'Utilisateur patient non trouvé'}), 404
        
        existing = Patient.query.filter_by(user_id=user_id).first()
        if existing:
            return jsonify({'error': 'Dossier médical déjà existant'}), 400
        
        data = request.json
        patient = Patient(
            user_id=user_id,
            nom=data.get('nom', user.nom),
            prenom=data.get('prenom', user.prenom),
            age=data['age'],
            sexe=data['sexe'],
            diabete=data.get('diabete', False),
            problemes_pulmonaires=data.get('problemes_pulmonaires', False),
            autres_antecedents=data.get('autres_antecedents', ''),
            created_at=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            doctor_id=session['user_id']
        )
        db.session.add(patient)
        db.session.commit()
        return jsonify({'message': 'Dossier médical créé', 'id': patient.id})
    except Exception as e:
        print(f"Create medical record error: {e}")
        return jsonify({'error': str(e)}), 500

# DOCTOR ROUTES
@app.route('/api/patients', methods=['GET'])
def get_patients():
    try:
        if 'user_id' not in session or session.get('user_role') != "doctor":
            return jsonify({'error': 'Non autorisé'}), 403
        patients = Patient.query.all()
        return jsonify([{
            'id': p.id, 'nom': p.nom or '', 'prenom': p.prenom or '', 'age': p.age or 0, 
            'sexe': p.sexe or '', 'diabete': p.diabete or False, 'problemes_pulmonaires': p.problemes_pulmonaires or False,
            'linked': p.user_id is not None
        } for p in patients])
    except Exception as e:
        print(f"Get patients error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/patients', methods=['POST'])
def create_patient():
    try:
        if 'user_id' not in session or session.get('user_role') != "doctor":
            return jsonify({'error': 'Non autorisé'}), 403
        data = request.json
        
        user_id = data.get('user_id', None)
        
        patient = Patient(
            user_id=user_id,
            nom=data['nom'],
            prenom=data['prenom'],
            age=data['age'],
            sexe=data['sexe'],
            diabete=data.get('diabete', False),
            problemes_pulmonaires=data.get('problemes_pulmonaires', False),
            autres_antecedents=data.get('autres_antecedents', ''),
            created_at=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            doctor_id=session['user_id']
        )
        db.session.add(patient)
        db.session.commit()
        return jsonify({'message': 'Patient créé', 'id': patient.id})
    except Exception as e:
        print(f"Create patient error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/patients_without_record', methods=['GET'])
def patients_without_record():
    try:
        if 'user_id' not in session or session.get('user_role') != "doctor":
            return jsonify({'error': 'Non autorisé'}), 403
        
        all_patients = User.query.filter_by(role='patient').all()
        patients_no_record = []
        for u in all_patients:
            if not Patient.query.filter_by(user_id=u.id).first():
                patients_no_record.append({
                    'user_id': u.id,
                    'nom': u.nom,
                    'prenom': u.prenom,
                    'email': u.email
                })
        
        return jsonify(patients_no_record)
    except Exception as e:
        print(f"Patients without record error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/patients/<int:id>', methods=['GET'])
def get_patient(id):
    try:
        if 'user_id' not in session or session.get('user_role') != "doctor":
            return jsonify({'error': 'Non autorisé'}), 403
        patient = Patient.query.get(id)
        if not patient:
            return jsonify({'error': 'Patient non trouvé'}), 404
        symptoms = Symptom.query.filter_by(patient_id=id).all()
        exams = RadioImage.query.filter_by(patient_id=id).all()
        diagnostics = Diagnostic.query.filter_by(patient_id=id).order_by(Diagnostic.id.desc()).all()
        return jsonify({
            'patient': {'id': patient.id, 'nom': patient.nom, 'prenom': patient.prenom, 
                        'age': patient.age, 'sexe': patient.sexe, 'diabete': patient.diabete,
                        'problemes_pulmonaires': patient.problemes_pulmonaires,
                        'autres_antecedents': patient.autres_antecedents or ''},
            'symptoms': [{'id': s.id, 'chest_pain': s.chest_pain, 'breath_problems': s.breath_problems,
                          'cold_sweat': s.cold_sweat, 'date': s.created_at} for s in symptoms],
            'exams': [{'id': e.id, 'ecg': e.ecg, 'mri': e.mri, 'pulse_rate': e.pulse_rate,
                       'tcho': e.tcho, 'fbs': e.fbs, 'echographie': e.echographie or '', 
                       'date': e.created_at} for e in exams],
            'diagnostics': [{'id': d.id, 'result': d.result, 'decision': d.decision,
                            'date': d.date} for d in diagnostics]
        })
    except Exception as e:
        print(f"Get patient error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/patients/<int:id>', methods=['DELETE'])
def delete_patient(id):
    try:
        if 'user_id' not in session or session.get('user_role') != "doctor":
            return jsonify({'error': 'Non autorisé'}), 403
        patient = Patient.query.get(id)
        if not patient:
            return jsonify({'error': 'Patient non trouvé'}), 404
        Symptom.query.filter_by(patient_id=id).delete()
        RadioImage.query.filter_by(patient_id=id).delete()
        Diagnostic.query.filter_by(patient_id=id).delete()
        db.session.delete(patient)
        db.session.commit()
        return jsonify({'message': 'Patient supprimé'})
    except Exception as e:
        print(f"Delete patient error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/symptoms', methods=['POST'])
def add_symptom():
    try:
        if 'user_id' not in session or session.get('user_role') != "doctor":
            return jsonify({'error': 'Non autorisé'}), 403
        data = request.json
        symptom = Symptom(
            patient_id=data['patient_id'],
            chest_pain=int(data['chest_pain']),
            breath_problems=int(data['breath_problems']),
            cold_sweat=data.get('cold_sweat', False),
            created_at=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        )
        db.session.add(symptom)
        db.session.commit()
        return jsonify({'message': 'Symptômes ajoutés', 'id': symptom.id})
    except Exception as e:
        print(f"Add symptom error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/exams', methods=['POST'])
def add_exam():
    try:
        if 'user_id' not in session or session.get('user_role') != "doctor":
            return jsonify({'error': 'Non autorisé'}), 403
        data = request.json
        exam = RadioImage(
            patient_id=data['patient_id'],
            ecg=int(data['ecg']), mri=int(data['mri']), pulse_rate=int(data['pulse_rate']),
            tcho=int(data['tcho']), fbs=int(data['fbs']), echographie=data.get('echographie', ''),
            created_at=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        )
        db.session.add(exam)
        db.session.commit()
        return jsonify({'message': 'Examens ajoutés', 'id': exam.id})
    except Exception as e:
        print(f"Add exam error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/diagnose/<int:patient_id>', methods=['POST'])
def diagnose(patient_id):
    try:
        if 'user_id' not in session or session.get('user_role') != "doctor":
            return jsonify({'error': 'Non autorisé'}), 403
        
        patient = Patient.query.get(patient_id)
        symptom = Symptom.query.filter_by(patient_id=patient_id).order_by(Symptom.id.desc()).first()
        exam = RadioImage.query.filter_by(patient_id=patient_id).order_by(RadioImage.id.desc()).first()
        
        if not patient or not symptom or not exam:
            return jsonify({'error': 'Données insuffisantes pour diagnostic'}), 400
        
        type_infarctus = "NSTEMI"
        gravite = "Modéré"
        decision = "Observation"
        
        if symptom.chest_pain == 2 and exam.ecg == 2 and exam.tcho > 200:
            type_infarctus = "STEMI"
            gravite = "Sévère"
            decision = "Opération urgente"
        elif symptom.chest_pain >= 1 and exam.ecg >= 1:
            gravite = "Élevé"
            decision = "Hospitalisation"
        
        diag = Diagnostic(
            patient_id=patient_id, doctor_id=session['user_id'],
            date=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            symptome=f"Chest:{symptom.chest_pain} Breath:{symptom.breath_problems}",
            tcho=exam.tcho,
            result=f"{type_infarctus} - {gravite}",
            decision=decision
        )
        db.session.add(diag)
        db.session.commit()
        
        return jsonify({'type': type_infarctus, 'gravite': gravite, 'decision': decision})
    except Exception as e:
        print(f"Diagnose error: {e}")
        return jsonify({'error': str(e)}), 500

# PATIENT ROUTES
@app.route('/api/my_info', methods=['GET'])
def my_info():
    try:
        if 'user_id' not in session or session.get('user_role') != "patient":
            return jsonify({'error': 'Non autorisé'}), 403
        uid = session.get('user_id')
        user = User.query.get(uid)
        
        patient = Patient.query.filter_by(user_id=uid).first()
        if not patient:
            patient = Patient.query.filter_by(nom=user.nom, prenom=user.prenom).first()
        
        patient_info = None
        if patient:
            patient_info = {
                'id': patient.id,
                'nom': patient.nom,
                'prenom': patient.prenom,
                'age': patient.age,
                'sexe': patient.sexe,
                'diabete': patient.diabete,
                'problemes_pulmonaires': patient.problemes_pulmonaires,
                'autres_antecedents': patient.autres_antecedents or '',
                'created_at': patient.created_at
            }
        
        return jsonify({
            'user': {'nom': user.nom, 'prenom': user.prenom, 'email': user.email},
            'patient': patient_info
        })
    except Exception as e:
        print(f"My info error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/my_diagnostics_full', methods=['GET'])
def my_diagnostics_full():
    try:
        if 'user_id' not in session or session.get('user_role') != "patient":
            return jsonify({'error': 'Non autorisé'}), 403
        
        uid = session.get('user_id')
        user = User.query.get(uid)
        
        patient = Patient.query.filter_by(user_id=uid).first()
        if not patient:
            patient = Patient.query.filter_by(nom=user.nom, prenom=user.prenom).first()
        
        if not patient:
            return jsonify({'diagnostics': [], 'symptoms': [], 'exams': []})
        
        diagnostics = Diagnostic.query.filter_by(patient_id=patient.id).order_by(Diagnostic.id.desc()).all()
        symptoms = Symptom.query.filter_by(patient_id=patient.id).order_by(Symptom.id.desc()).all()
        exams = RadioImage.query.filter_by(patient_id=patient.id).order_by(RadioImage.id.desc()).all()
        
        return jsonify({
            'diagnostics': [{
                'id': d.id,
                'date': d.date,
                'symptome': d.symptome,
                'tcho': d.tcho,
                'result': d.result,
                'decision': d.decision
            } for d in diagnostics],
            'symptoms': [{
                'id': s.id,
                'date': s.created_at,
                'chest_pain': s.chest_pain,
                'breath_problems': s.breath_problems,
                'cold_sweat': s.cold_sweat
            } for s in symptoms],
            'exams': [{
                'id': e.id,
                'date': e.created_at,
                'ecg': e.ecg,
                'mri': e.mri,
                'pulse_rate': e.pulse_rate,
                'tcho': e.tcho,
                'fbs': e.fbs,
                'echographie': e.echographie or ''
            } for e in exams]
        })
    except Exception as e:
        print(f"My diagnostics full error: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
