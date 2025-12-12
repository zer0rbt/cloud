#!/bin/bash

echo "--- ТЕСТ ПЕРСИСТЕНТНОСТИ ---"

echo "Вставка первой записи"
docker compose up --build -d
sleep 15
docker compose logs app | grep "Новая запись в БД"

docker compose down

echo -e "\n Повторный запуск"
docker compose up --build -d
sleep 15
FINAL_COUNT=$(docker compose logs app | grep -c "Новая запись в БД.")

docker compose logs app | grep "ВСЕ ЗАПИСИ ИЗ БД" -A 10

if [ "$FINAL_COUNT" -eq 3 ]; then
    echo "[OK] Обнаружено $FINAL_COUNT записи"
else
    echo "[NOT OK] Обнаружено $FINAL_COUNT записи"
fi

docker compose down -v
