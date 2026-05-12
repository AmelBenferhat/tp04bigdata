FROM python:3.11

WORKDIR /app

COPY server.py .

RUN pip install flask

CMD ["python", "server.py"]