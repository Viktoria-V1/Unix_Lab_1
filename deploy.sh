#!/bin/bash

# задаю основні змінні для скрипта
APP_NAME="lab1_app"
IMG_NAME="lab1_image"
PORT=5000
DATA_DIR="$PWD/app_data"

# примусово видаляю старий контейнер (був конфлікту імен))
docker rm -f $APP_NAME 2>/dev/null

echo "Building image..."
docker build -t $IMG_NAME .

# створюю папку на хості, якщо її ще немає
[ ! -d "$DATA_DIR" ] && mkdir "$DATA_DIR"

echo "Starting container..."
# запускаю контейнер у фоні і монтую папку з даними
docker run -d \
  -p $PORT:5000 \
  --name $APP_NAME \
  -v "$DATA_DIR:/app/data" \
  $IMG_NAME

echo "Done. Check http://localhost:$PORT/stats"
