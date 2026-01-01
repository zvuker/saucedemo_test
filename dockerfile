# Используем официальный Python 3.10 образ (на базе Debian)
FROM python:3.10-slim

# Устанавливаем системные зависимости для Chrome и GUI
RUN apt-get update && \
    apt-get install -y \
        wget \
        unzip \
        ca-certificates \
        libx11-xcb1 \
        libnss3 \
        libatk-bridge2.0-0 \
        libdrm2 \
        libxcomposite1 \
        libxdamage1 \
        libxrandr2 \
        libgbm1 \
        libasound2 \
        libpangocairo-1.0-0 \
        fonts-liberation \
        libappindicator3-1 \
        xdg-utils \
        libu2f-udev \
        libatspi2.0-0 && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Используем версию Chrome, которую Selenium Manager скачал в логах: 143.0.7499.169
ENV CHROME_VERSION="143.0.7499.169"

# Скачиваем и устанавливаем Chrome из chrome-for-testing
RUN wget -q "https://storage.googleapis.com/chrome-for-testing-public/${CHROME_VERSION}/linux64/chrome-linux64.zip" -O /tmp/chrome.zip && \
    unzip /tmp/chrome.zip -d /opt && \
    ln -sf /opt/chrome-linux64/chrome /usr/local/bin/google-chrome && \
    chmod +x /usr/local/bin/google-chrome && \
    rm -rf /tmp/chrome.zip

# Скачиваем совместимый ChromeDriver
RUN wget -q "https://storage.googleapis.com/chrome-for-testing-public/${CHROME_VERSION}/linux64/chromedriver-linux64.zip" -O /tmp/chromedriver.zip && \
    unzip /tmp/chromedriver.zip -d /tmp && \
    mv /tmp/chromedriver-linux64/chromedriver /usr/local/bin/chromedriver && \
    chmod +x /usr/local/bin/chromedriver && \
    rm -rf /tmp/chromedriver.zip

# Устанавливаем Python-зависимости
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем исходный код
COPY . .

# Запускаем тесты
CMD ["pytest", "-v", "--alluredir=./reports/allure-results"]