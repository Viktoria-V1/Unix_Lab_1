FROM python:3.9-slim

WORKDIR /app

# копіюю файл залежностей і встановлюю бібліотеки
COPY requirements.txt .
RUN pip install -r requirements.txt

# створюю папку для зберігання "бази даних"
RUN mkdir -p /app/data


COPY . .

# порт для Flask
EXPOSE 5000

CMD ["python", "app.py"]