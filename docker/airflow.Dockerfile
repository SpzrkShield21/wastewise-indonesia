# Pustaka proyek (pandas 3, numpy 2.4) dipasang di venv terpisah supaya tidak bentrok dengan Airflow.
FROM apache/airflow:3.1.8-python3.11

USER root
COPY requirements.txt /tmp/requirements.txt
RUN python -m venv /opt/wastewise-venv \
 && /opt/wastewise-venv/bin/pip install --no-cache-dir --upgrade pip \
 && /opt/wastewise-venv/bin/pip install --no-cache-dir -r /tmp/requirements.txt \
 && chown -R airflow:0 /opt/wastewise-venv
USER airflow