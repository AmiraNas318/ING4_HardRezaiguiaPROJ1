"""
Unit tests for ECA diagnostic rules.
Tests the business logic for heart attack diagnosis.
"""
import pytest
from eca_rules import rule_mi_diagnosis


class MockPatient:
    """Mock patient object for testing."""
    def __init__(self, history_diabetes=False):
        self.history_diabetes = history_diabetes


class MockSymptoms:
    """Mock symptoms object for testing."""
    def __init__(self, chest_pain=0, breath_pbs=0):
        self.chest_pain = chest_pain
        self.breath_pbs = breath_pbs


class MockRadioImage:
    """Mock radio image object for testing."""
    def __init__(self, mri=0, ecg=0, tcho=0):
        self.mri = mri
        self.ecg = ecg
        self.tcho = tcho


def test_st_diagnosis_all_positive():
    """Test ST diagnosis when all conditions are met."""
    patient = MockPatient(history_diabetes=True)
    symptoms = MockSymptoms(chest_pain=2, breath_pbs=1)
    radio = MockRadioImage(mri=1, ecg=1, tcho=25)
    
    result = rule_mi_diagnosis(patient, symptoms, radio)
    
    assert result['attack_status'] == 'ST'
    assert result['hospitalisation'] is True
    assert result['decision'] == 'OP1'


def test_nstemi_diagnosis_missing_condition():
    """Test NSTEMI diagnosis when conditions are not fully met."""
    patient = MockPatient(history_diabetes=False)
    symptoms = MockSymptoms(chest_pain=1, breath_pbs=0)
    radio = MockRadioImage(mri=0, ecg=1, tcho=15)
    
    result = rule_mi_diagnosis(patient, symptoms, radio)
    
    assert result['attack_status'] == 'NSTEMI'
    assert result['hospitalisation'] is False
    assert result['decision'] == 'OBS'


def test_nstemi_low_cholesterol():
    """Test NSTEMI diagnosis when cholesterol is below threshold."""
    patient = MockPatient(history_diabetes=True)
    symptoms = MockSymptoms(chest_pain=2, breath_pbs=1)
    radio = MockRadioImage(mri=1, ecg=1, tcho=15)  # Below 20
    
    result = rule_mi_diagnosis(patient, symptoms, radio)
    
    assert result['attack_status'] == 'NSTEMI'
