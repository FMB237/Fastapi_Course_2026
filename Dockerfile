FROM python:3.11-slim


WORKDIR /app  

COPY requirements.txt  .

RUN pip install --no-cache-dir  -r requirements.txt

COPY . .

EXPOSE 8000

CMD [ "uvicorn","auth.main:app","--host","0.0.0.0","--port","8000" ]
#RUN apt-get update && apt-get install -y dos2unix && rm -rf /var/lib/apt/lists/*
#RUN dos2unix entrypoint.sh && chmod +x entrypoint.sh

#CMD ["./entrypoint.sh"]