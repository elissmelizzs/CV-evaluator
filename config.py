import os

# --- Gemini API Iestatījumi ---
MODEL_NAME = 'gemini-2.5-flash'
TEMPERATURE = 0.3  

# --- Failu Iestatījumi ---
INPUT_DIR = 'sample_inputs'
OUTPUT_DIR = 'outputs'
PROMPT_FILE = 'prompts.md'
JD_FILE = os.path.join(INPUT_DIR, 'jd.txt')

# Kandidātu saraksts, kurus apstrādāt
CANDIDATE_IDS = [1, 2, 3] 

def get_cv_path(id):
    return os.path.join(INPUT_DIR, f'cv{id}.txt')

def get_json_path(id):
    return os.path.join(OUTPUT_DIR, f'cv{id}.json')

def get_report_path(id):
    return os.path.join(OUTPUT_DIR, f'cv{id}_report.md')