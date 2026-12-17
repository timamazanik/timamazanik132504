FROM python:3.11-slim

WORKDIR /app

EXPOSE 5000

COPY . .

RUN pip install --no-cache-dir -Ur requirements.txt
RUN python -m spacy download ru_core_news_sm

CMD ["python3", "./app.py"]
