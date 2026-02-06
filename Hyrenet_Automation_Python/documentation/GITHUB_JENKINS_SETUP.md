# GitHub & Jenkins Integration Guide

## PART 1: GitHub Repository Setup

### Step 1: Initialize Git Repository

```bash
cd /Users/mac/Desktop/Hyrenet_Automation_Python

# Initialize git
git init

# Add remote repository
git remote add origin https://github.com/YOUR_USERNAME/Hyrenet_Automation_Python.git

# Create .gitignore file
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
ENV/
env/
.venv

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store

# Reports
reports/test-report.html
test-report.html
.pytest_cache/

# Test Coverage
.coverage
htmlcov/

# Screenshots
screenshots/

# Logs
*.log
logs/

# Temporary files
temp/
tmp/
*.tmp

# Environment files
.env
.env.local
EOF

# Add all files
git add .

# Initial commit
git commit -m "Initial commit: Hyrenet Automation Framework with Python Selenium and Pytest"

# Create main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

### Step 2: Create GitHub Repository

1. Go to https://github.com/new
2. Enter Repository Name: `Hyrenet_Automation_Python`
3. Enter Description: `Selenium Automation Testing Framework with Python & Pytest for Hyrenet Application`
4. Choose Public or Private
5. Click "Create repository"
6. Copy the repository URL

### Step 3: Push Code to GitHub

```bash
# Add your GitHub credentials
git config --global user.name "Your Name"
git config --global user.email "your.email@gmail.com"

# Push to GitHub
git push -u origin main

# Verify
git log --oneline
```

### Step 4: Create GitHub Workflows (CI/CD)

Create `.github/workflows/pytest.yml`:

```yaml
name: Pytest Automation Tests

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    strategy:
      matrix:
        python-version: [3.8, 3.9, 3.10, 3.11]
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    
    - name: Run tests with pytest
      run: |
        pytest tests/ -v --html=reports/test-report.html --self-contained-html
    
    - name: Upload test report
      if: always()
      uses: actions/upload-artifact@v3
      with:
        name: test-report
        path: reports/test-report.html
    
    - name: Upload screenshots
      if: failure()
      uses: actions/upload-artifact@v3
      with:
        name: screenshots
        path: screenshots/
```

---

## PART 2: Jenkins Integration

### Step 1: Install Jenkins

```bash
# Using Homebrew (macOS)
brew install jenkins-lts

# Start Jenkins
brew services start jenkins-lts

# Access Jenkins at http://localhost:8080
```

### Step 2: Create Jenkinsfile

Create `Jenkinsfile` in root directory:

```groovy
pipeline {
    agent any
    
    options {
        buildDiscarder(logRotator(numToKeepStr: '10'))
        timestamps()
    }
    
    triggers {
        pollSCM('H/30 * * * *')
        githubPush()
    }
    
    parameters {
        choice(name: 'BROWSER', choices: ['chrome', 'firefox', 'safari'], description: 'Browser to use for testing')
        choice(name: 'TEST_SUITE', choices: ['all', 'login', 'ui', 'functional'], description: 'Test suite to run')
    }
    
    stages {
        stage('Checkout') {
            steps {
                checkout scm
                echo "Repository: ${GIT_URL}"
                echo "Branch: ${GIT_BRANCH}"
            }
        }
        
        stage('Setup') {
            steps {
                script {
                    echo "Setting up Python environment..."
                    sh '''
                        python3 -m venv venv
                        . venv/bin/activate
                        pip install --upgrade pip
                        pip install -r requirements.txt
                    '''
                }
            }
        }
        
        stage('Lint') {
            steps {
                script {
                    echo "Running code quality checks..."
                    sh '''
                        . venv/bin/activate
                        pip install pylint
                        pylint tests/ base/ pages/ utils/ --disable=all --enable=E,F || true
                    '''
                }
            }
        }
        
        stage('Run Tests') {
            steps {
                script {
                    def testCommand = "pytest tests/ -v --tb=short --html=reports/test-report.html --self-contained-html"
                    
                    if (params.TEST_SUITE == 'login') {
                        testCommand += " tests/test_login.py"
                    } else if (params.TEST_SUITE == 'ui') {
                        testCommand += " tests/test_ui.py"
                    } else if (params.TEST_SUITE == 'functional') {
                        testCommand += " tests/test_functional.py"
                    }
                    
                    echo "Running tests with: ${testCommand}"
                    sh '''
                        . venv/bin/activate
                        ''' + testCommand + '''
                    '''
                }
            }
        }
        
        stage('Generate Report') {
            steps {
                script {
                    echo "Generating test reports..."
                    sh '''
                        . venv/bin/activate
                        python3 reports/bug_report_template.py
                    '''
                }
            }
        }
        
        stage('Archive Results') {
            steps {
                archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
                archiveArtifacts artifacts: 'Bug_Report.csv', allowEmptyArchive: true
                publishHTML([
                    reportDir: 'reports',
                    reportFiles: 'test-report.html',
                    reportName: 'Pytest Report',
                    keepAll: true
                ])
            }
        }
    }
    
    post {
        always {
            junit testResults: 'test-results.xml', allowEmptyResults: true
            archiveArtifacts artifacts: 'screenshots/**', allowEmptyArchive: true
        }
        success {
            echo "✓ Build Successful!"
        }
        failure {
            echo "✗ Build Failed!"
            emailext(
                subject: "Build Failed: ${JOB_NAME} - ${BUILD_NUMBER}",
                body: """
                Check console output at ${BUILD_URL} to view the results.
                """,
                to: "${CHANGE_AUTHOR_EMAIL}"
            )
        }
    }
}
```

### Step 3: Configure Jenkins Job

1. Open Jenkins at http://localhost:8080
2. Click "New Item"
3. Enter Job Name: `Hyrenet_Automation_Tests`
4. Select "Pipeline"
5. Click OK
6. Configure:
   - **Pipeline**: Select "Pipeline script from SCM"
   - **SCM**: Git
   - **Repository URL**: https://github.com/YOUR_USERNAME/Hyrenet_Automation_Python.git
   - **Branch**: main
   - **Script Path**: Jenkinsfile
7. Click Save

### Step 4: Add GitHub Webhook

1. Go to GitHub repository Settings
2. Click "Webhooks" → "Add webhook"
3. Payload URL: `http://YOUR_JENKINS_IP:8080/github-webhook/`
4. Content type: `application/json`
5. Events: Push events
6. Click "Add webhook"

### Manual Test Execution

```bash
# Run Jenkins job manually
curl -X POST http://localhost:8080/job/Hyrenet_Automation_Tests/build

# With parameters
curl -X POST http://localhost:8080/job/Hyrenet_Automation_Tests/buildWithParameters \
  -d "BROWSER=chrome&TEST_SUITE=login"
```

---

## PART 3: Continuous Integration Workflow

### Development Workflow

```bash
# 1. Create feature branch
git checkout -b feature/add-more-tests

# 2. Make changes
nano tests/test_new_feature.py

# 3. Commit changes
git add .
git commit -m "Add new test cases for payment flow"

# 4. Push to GitHub
git push origin feature/add-more-tests

# 5. Create Pull Request on GitHub
# - GitHub will automatically run tests via workflow
# - Jenkins can also run tests if configured

# 6. After approval, merge to main
git checkout main
git pull origin main
git merge feature/add-more-tests
git push origin main

# 7. Automatic CI/CD triggers:
# - GitHub Actions runs all tests
# - Jenkins polls SCM or receives webhook
# - Test report generated
# - Artifacts archived
```

---

## PART 4: Repository Structure for GitHub

```
Hyrenet_Automation_Python/
├── .github/
│   └── workflows/
│       └── pytest.yml           ← GitHub Actions
├── base/
│   └── base_test.py
├── pages/
│   └── login_page.py
├── tests/
│   ├── test_login.py
│   ├── test_ui.py
│   ├── test_functional.py
│   └── test_debug.py
├── utils/
│   └── config_reader.py
├── documentation/
│   ├── README.md
│   ├── TEST_SCENARIOS.md
│   ├── TEST_CASE_TEMPLATE.md
│   └── RTM.md
├── reports/
│   ├── bug_report_template.py
│   └── test-report.html
├── screenshots/
├── .gitignore
├── config.ini
├── pytest.ini
├── Jenkinsfile              ← For Jenkins integration
├── requirements.txt
├── run_tests.py
├── conftest.py
└── README.md
```

---

## PART 5: README.md for GitHub

Create comprehensive README:

```markdown
# Hyrenet Automation Testing Framework

Python Selenium WebDriver automation framework for testing Hyrenet application with Pytest.

## Features

- ✓ Selenium WebDriver 4.18.1
- ✓ Pytest Testing Framework
- ✓ Page Object Model (POM)
- ✓ pytest-html Reporting
- ✓ Cross-browser Testing (Chrome, Firefox, Safari)
- ✓ Responsive Design Testing (Desktop, Tablet, Mobile)
- ✓ CI/CD Integration (GitHub Actions, Jenkins)

## Quick Start

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/Hyrenet_Automation_Python.git
cd Hyrenet_Automation_Python

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v

# Run specific test file
pytest tests/test_login.py -v

# Generate HTML report
pytest tests/ -v --html=reports/test-report.html --self-contained-html
```

## Test Coverage

- 5 Login Tests
- 5 UI Tests
- 5 Functional Tests
- 1 Debug/Inspector Test

Total: 16 test cases

## Bug Report

See [Bug_Report.csv](Bug_Report.csv) for detailed bug findings.

## Documentation

- [Test Scenarios](documentation/TEST_SCENARIOS.md)
- [Test Case Template](documentation/TEST_CASE_TEMPLATE.md)
- [Requirements Traceability Matrix](documentation/RTM.md)

## CI/CD

- GitHub Actions: Automatic test runs on push/PR
- Jenkins: Manual and scheduled test execution

## Author

Automated Testing Framework
Date: February 2026

## License

MIT
```

---

## Commands Summary

### GitHub Commands
```bash
git clone <repo-url>
git checkout -b <branch-name>
git add .
git commit -m "<message>"
git push origin <branch-name>
git pull origin main
```

### Jenkins Commands
```bash
curl -X POST http://localhost:8080/job/JOB_NAME/build
curl -X POST http://localhost:8080/job/JOB_NAME/buildWithParameters -d "PARAM=value"
```

### Pytest Commands
```bash
pytest tests/ -v
pytest tests/test_login.py -v
pytest tests/ -v --html=reports/test-report.html --self-contained-html
```

---

## Verification Checklist

- [ ] Git initialized and committed
- [ ] Remote repository added
- [ ] Code pushed to GitHub
- [ ] .gitignore created
- [ ] README.md on GitHub
- [ ] GitHub Actions workflow created
- [ ] Jenkins job configured
- [ ] Webhook configured
- [ ] First test run successful
- [ ] Reports generated
- [ ] Bug report CSV created
