@echo off
cd /d "%~dp0"
call venv\Scripts\activate
streamlit run multi_disease_diagnosis.py
pause