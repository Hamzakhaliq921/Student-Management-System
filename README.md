# Student Management System: End-to-End DevOps Pipeline

**Course:** DevOps (SEN-429), Bahria University Karachi Campus, Fall 2026
**Assignment:** #2 (CLO-2, Complex Engineering Problem)
**Student:** Hamza Khaliq
**Repository:** https://github.com/Hamzakhaliq921/Student-Management-System

A web-based Student Management System with a complete DevOps workflow: source control, CI with GitHub Actions, automated testing, Docker containerization, Infrastructure as Code with Terraform, configuration management with Ansible, and deployment with Docker Compose.

---

## 1. Application Overview

A Flask (Python) web app with a SQLite database and a responsive front end.

| Function | Description |
|----------|-------------|
| Add | Create a student (name, email, course) |
| View | List all students with live search and summary stats |
| Update | Edit a student through a modal dialog |
| Delete | Remove a student with confirmation |

### REST API

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/` | Web UI |
| GET | `/students` | List all students |
| POST | `/students` | Add a student |
| PUT | `/students/<id>` | Update a student |
| DELETE | `/students/<id>` | Delete a student |

### Tech stack

Python 3.12, Flask, SQLite, Gunicorn, HTML/CSS/JavaScript, Git/GitHub, GitHub Actions, pytest, Docker, Docker Compose, Terraform, Ansible, GitHub Codespaces.

---

## 2. Project Structure

```
.
├── .github/workflows/ci.yml   # GitHub Actions CI pipeline (Task 2)
├── ansible/
│   ├── inventory.ini          # Ansible inventory (Task 6)
│   └── playbook.yml           # Ansible playbook (Task 6)
├── terraform/
│   ├── main.tf                # Resources (Task 5)
│   ├── variables.tf           # Input variables
│   └── outputs.tf             # Outputs
├── static/
│   ├── app.js                 # Front-end logic
│   └── style.css              # Styling (responsive, dark mode)
├── templates/index.html       # Main page
├── app.py                     # Flask application and API
├── test_app.py                # Automated tests (Task 3)
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Container image (Task 4)
├── docker-compose.yml         # Compose deployment (Tasks 4 and 7)
├── .dockerignore
├── .gitignore
└── screenshots/               # Evidence for each task
```

---

## 3. Development Environment

Everything was built in **GitHub Codespaces** using only free and open-source tools (no paid cloud services).

Install Terraform and Ansible in the Codespace:

```bash
wget -O- https://apt.releases.hashicorp.com/gpg | sudo gpg --dearmor -o /usr/share/keyrings/hashicorp.gpg
echo "deb [signed-by=/usr/share/keyrings/hashicorp.gpg] https://apt.releases.hashicorp.com $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/hashicorp.list
sudo apt update && sudo apt install -y terraform ansible
terraform -version && ansible --version && docker --version
```

---

## 4. Implementation, Task by Task

### Task 1: Source Code Management (Git and GitHub)

- Created the repository and pushed the source code.
- Branches: `main`, `development`, and feature branches (`feature/gitignore-and-docs`, `feature/ci-pipeline`, `feature/docker-setup`, `feature/ui-redesign`, `feature/terraform`, `feature/ansible`, `feature/v2-update`, `feature/readme-update`).
- Branching model: feature branch → Pull Request → `development` → Pull Request → `main`.
- Made more than three meaningful commits (app, .gitignore, README, tests, CI, Docker, UI, Terraform, Ansible, v2).
- Feature branches were merged into `development` through Pull Requests.

![Branches](screenshots/task1-branches.png)
![Merged PR](screenshots/task1-merged-pr.png)
![Git log](screenshots/task1-git-log.png)

### Task 2: Build and Continuous Integration (GitHub Actions)

Workflow file: `.github/workflows/ci.yml`. It runs on every push to `main`, `development` and `feature/**`, and on pull requests. Steps:

1. Checkout source code (`actions/checkout`)
2. Set up Python 3.12
3. Build: install dependencies from `requirements.txt`
4. Run automated tests with `pytest`

![CI success](screenshots/task2-ci-success.png)

### Task 3: Automated Testing

`test_app.py` contains four pytest test cases, one per CRUD function. Each test uses a temporary database, so tests are isolated from real data.

| Test | Verifies |
|------|----------|
| `test_add_student` | POST returns 201 |
| `test_view_students` | GET returns the added student |
| `test_update_student` | PUT changes the stored name |
| `test_delete_student` | DELETE returns 204 and the list is empty |

```bash
pip install -r requirements.txt
pytest -v
```

The tests also run automatically in the CI pipeline.

![Pytest output](screenshots/task3-pytest.png)

### Task 4: Containerization (Docker)

- `Dockerfile`: based on `python:3.12-slim`, installs dependencies, runs the app with Gunicorn on port 5000.
- `docker-compose.yml`: builds the image, maps port `5000:5000`, and mounts the named volume `student-data` at `/data` so the SQLite database survives restarts and redeployments. The database is embedded (SQLite), so no separate database service is needed.

```bash
docker build -t student-app:1.0 .
docker run -d -p 5000:5000 --name student-test student-app:1.0
docker rm -f student-test
docker compose up -d --build
docker compose ps
```

![Docker build](screenshots/task4-docker-build.png)
![Compose ps](screenshots/task4-compose-ps.png)
![App in browser](screenshots/task4-browser.png)

### Task 5: Infrastructure as Code (Terraform)

Uses the local **Docker provider** (`kreuzwerker/docker`), so no paid cloud is needed. It defines two resources:

- `docker_image.nginx`: pulls the nginx image
- `docker_container.web`: runs it with port mapping

Input variables: `image_name`, `container_name`, `external_port`. Outputs: `container_name`, `access_url`.

```bash
cd terraform
terraform init
terraform validate
terraform plan
terraform apply -auto-approve
terraform output
terraform destroy -auto-approve
```

State files and the `.terraform/` cache are excluded through `.gitignore`.

![Terraform init](screenshots/task5-init.png)
![Terraform validate](screenshots/task5-validate.png)
![Terraform plan](screenshots/task5-plan.png)
![Terraform apply](screenshots/task5-apply.png)
![Terraform output](screenshots/task5-output.png)
![Terraform destroy](screenshots/task5-destroy.png)

### Task 6: Configuration Management (Ansible)

- `ansible/inventory.ini`: targets `localhost` with a local connection.
- `ansible/playbook.yml`: three tasks: install dependencies (`git`, `curl`, `python3-pip`), create `/opt/student-app`, and write the application environment file `/opt/student-app/app.env`.

```bash
cd ansible
ansible-playbook -i inventory.ini playbook.yml
ansible-playbook -i inventory.ini playbook.yml
```

**Idempotency:** the first run reports `changed` tasks. The second run reports `changed=0`, which shows that running the playbook again makes no unwanted changes.

![Ansible first run](screenshots/task6-run1.png)
![Ansible second run (idempotent)](screenshots/task6-run2-idempotent.png)

### Task 7: Application Deployment

1. Deployed v1 with Docker Compose (`docker compose up -d --build`).
2. Opened the app in the browser through the Codespaces forwarded port 5000.
3. Verified all four functions: Add, View, Update, Delete.
4. Released **v2**: changed the version badge and title in `templates/index.html`, committed, pushed, and redeployed with `docker compose up -d --build`. The data persisted because of the `student-data` volume.

![v1 running](screenshots/task7-v1.png)
![Add](screenshots/task7-add.png)
![View](screenshots/task7-view.png)
![Update](screenshots/task7-update.png)
![Delete](screenshots/task7-delete.png)
![v2 deployed](screenshots/task7-v2.png)

---

## 5. How to Run This Project

**Locally**

```bash
git clone https://github.com/Hamzakhaliq921/Student-Management-System.git
cd Student-Management-System
pip install -r requirements.txt
python app.py            # http://localhost:5000
```

**With Docker Compose**

```bash
docker compose up -d --build
# open http://localhost:5000
docker compose down      # stop
```

**Run the tests**

```bash
pytest -v
```

---

## 6. Workflow Summary

```
Developer → feature branch → push → GitHub Actions (build + test)
         → Pull Request → development → Pull Request → main
         → Docker image → Docker Compose deployment
Infrastructure: Terraform (Docker provider)
Configuration:  Ansible (localhost)
```
