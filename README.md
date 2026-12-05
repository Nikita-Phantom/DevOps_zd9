# DevOps_zd9



### 1. Разворачиваем миникуб

Скачиваем и устанавливаем kubectl

<img width="1270" height="154" alt="image" src="https://github.com/user-attachments/assets/f1896223-9710-4519-b478-4e9d3461384f" />


Скачали и установили миникуб

<img width="1277" height="185" alt="image" src="https://github.com/user-attachments/assets/c09420a5-48d1-431d-9ac2-9e2a42e49fe9" />


Запускаем миникуб и проверяем миникуб и кубер

<img width="792" height="460" alt="image" src="https://github.com/user-attachments/assets/64345043-c44b-4476-a15e-eb214f2b8006" />



### 3. Собираем образы будущих контейнеров и прокидываем их внутрь миникуба


Модификация flask

<img width="879" height="409" alt="image" src="https://github.com/user-attachments/assets/d731137a-c637-4a4d-b44e-22afb11199f3" />



Делаем образы контейнеров и делаем их доступными в кластере кубера

<img width="1273" height="1374" alt="image" src="https://github.com/user-attachments/assets/c39abb6c-5b54-403c-8863-49cdefe28811" />


Загружаем готовый образ редиса внутрь кластера и проверяем доступность образов

<img width="910" height="245" alt="image" src="https://github.com/user-attachments/assets/a040df75-67e4-41ff-9fc6-348b064be9ae" />



### 4,5,6,7. Создаем манифесты

манифест для flask

<img width="832" height="496" alt="image" src="https://github.com/user-attachments/assets/972391c5-7026-4804-a98d-1b5f9aaad254" />


манифест для flask-service UPD: удалил externalIPs, так как она конфликтовала с туннелем.

<img width="848" height="301" alt="image" src="https://github.com/user-attachments/assets/316a8ec7-77e8-4bab-9e33-3ae8a71f840c" />


манифест для redis

<img width="825" height="418" alt="image" src="https://github.com/user-attachments/assets/706c726f-5192-451c-9680-584ff4362f99" />


манифест для redis-service

<img width="864" height="319" alt="image" src="https://github.com/user-attachments/assets/009aa84e-5000-4595-8357-f92ac6b9aedd" />


Применяем манифесты k8s и смотрим статусы

<img width="726" height="334" alt="image" src="https://github.com/user-attachments/assets/6c0f6e9b-d594-431c-95c1-cbb623f9cbbb" />


Пробрасываем порт 8000

<img width="1155" height="209" alt="image" src="https://github.com/user-attachments/assets/f5127332-5f53-447f-bbbc-45ec3d248e7d" />


в отдельном терминале запускаем туннель

<img width="1096" height="676" alt="image" src="https://github.com/user-attachments/assets/980b8cec-1314-42f8-8c46-863c9c1d4ac7" />



### 8. Обновляем веб-сервисы на новую версию

Обновляем приложение

<img width="1013" height="430" alt="image" src="https://github.com/user-attachments/assets/b5ad6b54-78cf-4a62-aa9d-bbd4b216daee" />


Обновляем поды пересобирая образы

<img width="1069" height="795" alt="image" src="https://github.com/user-attachments/assets/f966441a-3975-49b4-9c7b-10e2042f7fe1" />


Пересоздали реплики подов на новую версию

<img width="950" height="965" alt="image" src="https://github.com/user-attachments/assets/b3c151f5-2283-43b5-aec7-a77d3fa69567" />


<img width="862" height="159" alt="image" src="https://github.com/user-attachments/assets/135c6a49-bfc3-4e5c-983a-d0e906c5eddd" />


























