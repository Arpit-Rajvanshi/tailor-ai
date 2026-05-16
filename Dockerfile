# Use a multi-stage build or run both in one container using supervisord.
# For simplicity in many PaaS, we run both using a simple bash script.
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY backend/requirements.txt backend/
COPY frontend/requirements.txt frontend/

RUN pip install --no-cache-dir -r backend/requirements.txt
RUN pip install --no-cache-dir -r frontend/requirements.txt

# Copy source code
COPY backend/ backend/
COPY frontend/ frontend/

# Copy config template
COPY .env.example .env

# Expose ports
EXPOSE 8000
EXPOSE 8501

# Setup a startup script
RUN echo '#!/bin/bash\n\
# Start backend\n\
uvicorn backend.main:app --host 0.0.0.0 --port 8000 &\n\
\n\
# Start frontend\n\
streamlit run frontend/app.py --server.port 8501 --server.address 0.0.0.0\n\
' > start.sh

RUN chmod +x start.sh

CMD ["./start.sh"]
