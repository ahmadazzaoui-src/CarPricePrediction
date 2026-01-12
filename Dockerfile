# 1️⃣ Image de base légère avec Python
FROM python:3.10-slim


# 3️⃣ Définir le dossier de travail
WORKDIR /app

# 4️⃣ Copier les dépendances d'abord (optimisation du cache Docker)
COPY requirements.txt .

# 5️⃣ Installer les dépendances
RUN pip install --no-cache-dir -r requirements.txt

# 6️⃣ Copier le code de l’application
COPY . .

# 7️⃣ Exposer le port Streamlit
EXPOSE 8501

# 8️⃣ Commande pour lancer Streamlit
CMD ["streamlit", "run", "streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
