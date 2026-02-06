# Test Case Template and Format

## STANDARD TEST CASE TEMPLATE

```
═══════════════════════════════════════════════════════════════════════
TEST CASE FORMAT FOR HYRENET AUTOMATION FRAMEWORK
═══════════════════════════════════════════════════════════════════════
```

### Header Information
```
Test Case ID:           [TC_LOGIN_001]
Test Case Title:        [Verify successful login with valid credentials]
Requirement ID:         [REQ_AUTH_001]
Module:                 [Authentication / Login]
Test Type:              [Functional / Regression / Smoke / etc.]
Priority:               [High / Medium / Low]
Test Data Required:     [Yes / No]
Pre-conditions:         [What must be true before test runs]
```

### Test Execution Details
```
Steps:
1. Open browser
2. Navigate to https://app.hyrenet.in/
3. Enter email: hyrenet+bugathon@guvi.in
4. Enter password: hyrenettest@123
5. Click Sign-in button
6. Wait 5 seconds for page load

Expected Result:
- User is redirected to dashboard
- URL changes to https://app.hyrenet.in/dashboard
- User is logged in (verified by session cookie)

Actual Result:
[To be filled during execution]

Status:
[PASS / FAIL / BLOCKED / SKIPPED]

Screenshots:
[Path to screenshots folder]

Execution Time: [e.g., 9.91 seconds]
Executed By:    [Tester Name]
Executed Date:  [Date]
```

---

## TEST CASE EXAMPLES FROM FRAMEWORK

### TC_LOGIN_001: Verify Login Page Display
```
├─ ID: TC_LOGIN_001
├─ Title: Verify login page is displayed correctly
├─ Type: Smoke / Functional
├─ Priority: High
├─ Pre-req: None
├─ Test Data: None
└─ Steps:
   1. Navigate to https://app.hyrenet.in/
   2. Verify page loads
   3. Assert email field visible: (By.ID, "email")
   4. Assert password field visible: (By.ID, "password")
   5. Assert login button visible: (By.ID, "submit")
   
   Expected: All elements displayed
   Actual: [Run test_login.py::TestLogin::test_01_login_page_displayed]
```

### TC_LOGIN_002: Successful Login
```
├─ ID: TC_LOGIN_002
├─ Title: User can login with valid credentials
├─ Type: Functional
├─ Priority: Critical
├─ Pre-req: Valid account exists (hyrenet+bugathon@guvi.in)
├─ Test Data: 
│  ├─ Email: hyrenet+bugathon@guvi.in
│  └─ Password: hyrenettest@123
└─ Steps:
   1. Navigate to login page
   2. Enter email: hyrenet+bugathon@guvi.in
   3. Enter password: hyrenettest@123
   4. Click Sign-in button
   5. Wait for redirect
   
   Expected: Redirected to /dashboard
   Actual: [Run test_login.py::TestLogin::test_02_successful_login]
```

### TC_LOGIN_003: Save Username
```
├─ ID: TC_LOGIN_003
├─ Title: Username saved after login
├─ Type: Functional
├─ Priority: Medium
├─ Pre-req: None
├─ Test Data: Email: hyrenet+bugathon@guvi.in
└─ Steps:
   1. Navigate to login page
   2. Enter email in email field
   3. Get email field value
   4. Assert value == entered email
   
   Expected: Email is retained in field
   Actual: [Run test_login.py::TestLogin::test_03_save_username]
```

### TC_LOGIN_004: Invalid Credentials
```
├─ ID: TC_LOGIN_004
├─ Title: Error shown for invalid credentials
├─ Type: Negative / Functional
├─ Priority: High
├─ Pre-req: None
├─ Test Data:
│  ├─ Email: invalid@email.com
│  └─ Password: wrongpassword
└─ Steps:
   1. Navigate to login page
   2. Enter invalid email
   3. Enter invalid password
   4. Click Sign-in
   5. Verify error message
   
   Expected: Error message displayed
   Actual: [Run test_login.py::TestLogin::test_04_invalid_credentials]
```

### TC_LOGIN_005: Empty Credentials Validation
```
├─ ID: TC_LOGIN_005
├─ Title: Empty fields validation
├─ Type: Negative / Functional
├─ Priority: High
├─ Pre-req: None
├─ Test Data: None (empty fields)
└─ Steps:
   1. Navigate to login page
   2. Leave email field empty
   3. Leave password field empty
   4. Click Sign-in
   
   Expected: Validation error shown
   Actual: [Run test_login.py::TestLogin::test_05_empty_credentials]
```

### TC_UI_001: Page Title
```
├─ ID: TC_UI_001
├─ Title: Verify page title
├─ Type: Functional
├─ Priority: Low
└─ Steps:
   1. Load login page
   2. Get page title
   3. Assert title == "Hyre"
   
   Expected: Page title is "Hyre"
```

### TC_UI_002: Login Form Elements
```
├─ ID: TC_UI_002
├─ Title: All form elements rendered
├─ Type: Functional
├─ Priority: Medium
└─ Steps:
   1. Load login page
   2. Verify input field types
   3. Verify labels present
   4. Verify proper HTML structure
```

### TC_UI_003: Logo Display
```
├─ ID: TC_UI_003
├─ Title: Logo visible and functional
├─ Type: Functional
├─ Priority: Low
└─ Steps:
   1. Load login page
   2. Verify logo element exists
   3. Verify logo is visible
   4. Verify logo is clickable
```

### TC_UI_004: Responsive Design
```
├─ ID: TC_UI_004
├─ Title: Responsive design on multiple resolutions
├─ Type: Functional
├─ Priority: High
├─ Test Data:
│  ├─ Desktop: 1920x1080
│  ├─ Tablet: 768x1024
│  └─ Mobile: 375x667
└─ Steps:
   1. Test page on each resolution
   2. Verify elements visible
   3. Verify no overflow
   4. Verify buttons clickable
```

### TC_UI_005: Page Load Time
```
├─ ID: TC_UI_005
├─ Title: Page load performance
├─ Type: Performance
├─ Priority: Medium
└─ Steps:
   1. Clear cache
   2. Measure load time
   3. Assert time < 3 seconds
   
   Expected: Load time < 3 seconds
```

### TC_FUNC_001: Remember Me
```
├─ ID: TC_FUNC_001
├─ Title: Remember Me saves credentials
├─ Type: Functional
├─ Priority: Medium
└─ Steps:
   1. Check Remember Me checkbox
   2. Login
   3. Logout
   4. Return to login
   5. Verify credentials pre-filled
```

### TC_FUNC_002: Forgot Password
```
├─ ID: TC_FUNC_002
├─ Title: Forgot Password navigation
├─ Type: Functional
├─ Priority: High
└─ Steps:
   1. Click Forgot Password link
   2. Verify page redirect
   3. Verify page loads
   
   Expected: Redirected to /forgot-password
```

### TC_FUNC_003: Password Visibility
```
├─ ID: TC_FUNC_003
├─ Title: Password visibility toggle
├─ Type: Functional
├─ Priority: Medium
└─ Steps:
   1. Enter password in field
   2. Toggle visibility
   3. Verify password visible
   4. Toggle again
   5. Verify password hidden
```

### TC_FUNC_004: Form Submission
```
├─ ID: TC_FUNC_004
├─ Title: Form data submission
├─ Type: Functional
├─ Priority: Critical
└─ Steps:
   1. Fill all form fields
   2. Submit form
   3. Verify POST request
   4. Verify all data included
```

### TC_FUNC_005: Keyboard Navigation
```
├─ ID: TC_FUNC_005
├─ Title: Keyboard navigation
├─ Type: Functional
├─ Priority: Medium
└─ Steps:
   1. Tab through form fields
   2. Verify focus moves correctly
   3. Press Enter to submit
   4. Verify form submission
```

---

## TEST EXECUTION SUMMARY

| Test Case ID | Title | Status | Execution Time | Notes |
|--------------|-------|--------|-----------------|-------|
| TC_LOGIN_001 | Login Page Display | ✓ PASS | 4.2s | All elements visible |
| TC_LOGIN_002 | Successful Login | ✓ PASS | 9.9s | Redirect successful |
| TC_LOGIN_003 | Save Username | ✓ PASS | 5.1s | Email retained |
| TC_LOGIN_004 | Invalid Credentials | Need to run | - | Error handling |
| TC_LOGIN_005 | Empty Validation | Need to run | - | Field validation |
| TC_UI_001 | Page Title | Need to run | - | Meta tags |
| TC_UI_002 | Form Elements | Need to run | - | HTML structure |
| TC_UI_003 | Logo Display | Need to run | - | Logo rendering |
| TC_UI_004 | Responsive Design | Need to run | - | Multi-resolution |
| TC_UI_005 | Page Load Time | Need to run | - | Performance |
| TC_FUNC_001 | Remember Me | Need to run | - | Session saving |
| TC_FUNC_002 | Forgot Password | Need to run | - | Navigation |
| TC_FUNC_003 | Password Visibility | Need to run | - | Input toggle |
| TC_FUNC_004 | Form Submission | ✓ PASS | 2.1s | POST request |
| TC_FUNC_005 | Keyboard Navigation | Need to run | - | A11y |

---

## RUNNING TESTS VIA PYTEST

```bash
# Run all tests
pytest tests/ -v --tb=short

# Run specific test
pytest tests/test_login.py::TestLogin::test_02_successful_login -v

# Run with HTML report
pytest tests/ -v --html=reports/test-report.html --self-contained-html

# Run with screenshots
pytest tests/ -v --screenshots

# Run with markers
pytest tests/ -m "smoke" -v
```
