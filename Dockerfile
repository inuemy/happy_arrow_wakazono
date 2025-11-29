# Python 3.13 の公式イメージ（軽量 slim）
FROM python:3.13-slim

# 作業ディレクトリ
WORKDIR /app

# システムパッケージと必要ライブラリのインストール
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Python のログをバッファしない
ENV PYTHONUNBUFFERED=1

# 必要なライブラリをコピーしてインストール
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# プロジェクトをコピー
COPY . /app
