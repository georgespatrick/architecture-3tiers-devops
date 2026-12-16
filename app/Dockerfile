FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
# Securite DevSecOps : creer un utilisateur limite au lieu de root
RUN useradd -m devopsuser
USER devopsuser

EXPOSE 5000
CMD ["python", "app.py"]
