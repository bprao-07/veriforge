FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends iverilog yosys graphviz && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY server.py examples.py limited_exec.py ./
COPY web ./web
RUN useradd -m -u 10001 forge
USER forge
ENV HOST=0.0.0.0 PORT=8000 PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["python","server.py"]
