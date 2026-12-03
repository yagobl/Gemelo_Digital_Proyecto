FROM python:3.12-slim
WORKDIR /app
COPY *.py *.gltf *.html ./
COPY evidencia/ evidencia/
RUN useradd --create-home ascensor && mkdir var && chown ascensor var
USER ascensor
CMD ["python","servidor.py","--host","0.0.0.0"]
