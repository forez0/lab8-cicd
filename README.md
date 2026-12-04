# Лабораторна робота №8 — CI/CD Pipeline (Jenkins + Docker + Behave + Allure)

UI-тести сайту https://www.saucedemo.com (Behave + Selenium, Page Object), які запускає Jenkins у Docker.

**Quality Gate:** Checkout → Static Code Analysis (Pylint) → Install Dependencies → Run UI Tests → Allure Report (`post { always }`).

## Структура

```
Dockerfile            — образ Jenkins з Python, Chromium, chromedriver, Allure і плагінами
Jenkinsfile           — Pipeline as Code (+ Poll SCM кожні ~5 хв)
requirements.txt
.pylintrc             — налаштування лінтера
pages/                — Page Object: base_page, login_page, inventory_page
features/
  login.feature, cart.feature
  environment.py      — headless Chrome (--headless, --no-sandbox, --disable-dev-shm-usage, 1920x1080)
  steps/              — кроки Behave
```

## 1. Запуск Jenkins у Docker

```bash
docker build -t my-jenkins .
docker run -d -p 8080:8080 -p 50000:50000 --shm-size=2g \
  -v jenkins_home:/var/jenkins_home --name jenkins my-jenkins
```

Пароль для першого входу:

```bash
docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

Відкрийте http://localhost:8080 → **Install suggested plugins** → створіть адміністратора.

Перевірка інструментів у контейнері:

```bash
docker exec jenkins python3 --version
docker exec jenkins chromium --version
docker exec jenkins chromedriver --version
docker exec jenkins allure --version
```

## 2. Налаштування Allure у Jenkins (один раз)

**Manage Jenkins → Tools → Allure Commandline installations → Add Allure Commandline**
- Name: `allure`
- зніміть позначку *Install automatically*
- Installation directory: `/opt/allure-2.30.0`
- **Save**

## 3. Pipeline Job

1. **New Item** → назва `lab8-pipeline` → **Pipeline** → OK.
2. **Pipeline → Definition:** *Pipeline script from SCM*.
3. **SCM:** Git, Repository URL: `https://github.com/<ВАШ_ЛОГІН>/<ВАШ_РЕПО>.git`.
4. **Branch Specifier:** `*/main`.
5. **Script Path:** `Jenkinsfile`.
6. **Save → Build Now.**

Тригер `pollSCM('H/5 * * * *')` записаний прямо в Jenkinsfile і активується після першої збірки.
Webhook з GitHub не дійде до `localhost` без тунелю (ngrok), тому використовується Poll SCM.

## 4. Локальний запуск (необов'язково)

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pylint --recursive=y features/ pages/
behave                      # headless
HEADLESS=false behave       # з видимим браузером (Linux/macOS)
```
