FROM python:3.12-slim AS build
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN useradd --system --uid 10001 appuser
WORKDIR /app
COPY --from=build /install /usr/local
COPY app.py .
USER appuser
EXPOSE 5000
CMD ["python","app.py"]
