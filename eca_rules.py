def rule_mi_diagnosis(patient, symptoms, radio_image):
    # ECA-Driven rule from your diagram
    if patient.history_diabetes \
        and symptoms.chest_pain == 2 \
        and symptoms.breath_pbs == 1 \
        and radio_image.mri == 1 \
        and radio_image.ecg == 1 \
        and radio_image.tcho > 20:
        return {
            'attack_status': 'ST',
            'hospitalisation': True,
            'decision': 'OP1'  # ou autre action
        }
    return {
        'attack_status': 'NSTEMI',
        'hospitalisation': False,
        'decision': 'OBS'
    }
