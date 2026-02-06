# Requirements Traceability Matrix (RTM)

## Project: Hyrenet Automation Testing
**Framework:** Python Selenium + Pytest  
**Date:** February 2026  
**Version:** 1.0

---

## BUSINESS REQUIREMENTS

| Req ID | Requirement Description | Type | Priority | Status |
|--------|------------------------|------|----------|--------|
| REQ_AUTH_001 | User login with valid credentials | Functional | Critical | ✓ Implemented |
| REQ_AUTH_002 | Login page display | Functional | High | ✓ Implemented |
| REQ_AUTH_003 | Invalid credentials handling | Functional | High | ✓ Implemented |
| REQ_AUTH_004 | Empty field validation | Functional | High | ✓ Implemented |
| REQ_AUTH_005 | Remember Me functionality | Functional | Medium | ✓ Implemented |
| REQ_AUTH_006 | Forgot Password link navigation | Functional | High | ✓ Implemented |
| REQ_UI_001 | Responsive design (Desktop/Tablet/Mobile) | Non-Functional | High | ✓ Implemented |
| REQ_UI_002 | Cross-browser compatibility | Non-Functional | High | ✓ Implemented |
| REQ_UI_003 | Page load performance (< 3 seconds) | Non-Functional | Medium | ✓ Implemented |
| REQ_SEC_001 | Password masking in input field | Security | High | ✓ Implemented |
| REQ_SEC_002 | Secure session management | Security | Critical | ✓ Implemented |
| REQ_ACC_001 | Keyboard navigation support | Accessibility | Medium | ✓ Implemented |

---

## REQUIREMENTS TO TEST CASE MAPPING

### Authentication Requirements

#### REQ_AUTH_001: User login with valid credentials
```
├─ Description: Users must be able to login with valid email and password
├─ Test Cases:
│  ├─ TC_LOGIN_002: Successful login with valid credentials
│  └─ TC_FUNC_004: Form submission verification
├─ Verification:
│  ├─ Dashboard page loads after login
│  ├─ Session is created
│  └─ User data is populated
└─ Status: ✓ PASSED (Verified 2025-02-06)
```

#### REQ_AUTH_002: Login page display
```
├─ Description: Login page must display all required fields and elements
├─ Test Cases:
│  ├─ TC_LOGIN_001: Login page display
│  ├─ TC_UI_002: Form elements rendering
│  └─ TC_UI_003: Logo display
├─ Verification:
│  ├─ Email field visible (By.ID, "email")
│  ├─ Password field visible (By.ID, "password")
│  ├─ Login button visible (By.ID, "submit")
│  ├─ Forgot Password link visible
│  └─ Sign up link visible
└─ Status: ✓ PASSED (Verified 2025-02-06)
```

#### REQ_AUTH_003: Invalid credentials handling
```
├─ Description: System must show error for invalid credentials
├─ Test Cases:
│  └─ TC_LOGIN_004: Invalid credentials error message
├─ Verification:
│  ├─ Error message displayed on invalid login
│  ├─ User not logged in
│  └─ Dashboard not accessible
└─ Status: Need to Execute
```

#### REQ_AUTH_004: Empty field validation
```
├─ Description: System must validate empty mandatory fields
├─ Test Cases:
│  └─ TC_LOGIN_005: Empty credentials validation
├─ Verification:
│  ├─ Validation error shown for empty email
│  ├─ Validation error shown for empty password
│  └─ Login button disabled or shows error
└─ Status: Need to Execute
```

#### REQ_AUTH_005: Remember Me functionality
```
├─ Description: Remember Me checkbox saves credentials
├─ Test Cases:
│  └─ TC_FUNC_001: Remember Me toggle
├─ Verification:
│  ├─ Checkbox saves user email
│  ├─ Credentials pre-filled on next visit
│  └─ Session maintained
└─ Status: Need to Execute
```

#### REQ_AUTH_006: Forgot Password link navigation
```
├─ Description: Forgot Password link navigates to recovery page
├─ Test Cases:
│  └─ TC_FUNC_002: Forgot Password navigation
├─ Verification:
│  ├─ Link is clickable
│  ├─ Redirects to /forgot-password
│  └─ Recovery form loads
└─ Status: Need to Execute
```

---

### UI/UX Requirements

#### REQ_UI_001: Responsive design
```
├─ Description: Application works on Desktop, Tablet, Mobile
├─ Test Cases:
│  └─ TC_UI_004: Responsive design testing
├─ Test Resolutions:
│  ├─ Desktop: 1920x1080
│  ├─ Tablet: 768x1024
│  └─ Mobile: 375x667
├─ Verification:
│  ├─ Elements visible on all resolutions
│  ├─ No overlapping elements
│  ├─ Buttons clickable on all sizes
│  └─ No horizontal scrolling
└─ Status: Need to Execute
```

#### REQ_UI_002: Cross-browser compatibility
```
├─ Description: Application works on Chrome, Firefox, Safari, Edge
├─ Test Browsers:
│  ├─ Chrome (Latest)
│  ├─ Firefox (Latest)
│  ├─ Safari (Latest)
│  └─ Edge (Latest)
├─ Verification:
│  ├─ All elements render correctly
│  ├─ CSS applied properly
│  ├─ JavaScript functions work
│  └─ No console errors
└─ Status: Need to Execute
```

#### REQ_UI_003: Page load performance
```
├─ Description: Page must load in < 3 seconds
├─ Test Cases:
│  └─ TC_UI_005: Page load time measurement
├─ Verification:
│  ├─ Initial load < 3 seconds
│  ├─ DOM ready < 2 seconds
│  └─ All resources loaded
└─ Status: Need to Execute
```

---

### Security Requirements

#### REQ_SEC_001: Password masking
```
├─ Description: Password field must mask input
├─ Test Cases:
│  └─ TC_FUNC_003: Password visibility toggle
├─ Verification:
│  ├─ Password field type is "password"
│  ├─ Parent input attributes correct
│  └─ Toggle shows/hides password
└─ Status: Need to Execute
```

#### REQ_SEC_002: Secure session management
```
├─ Description: Sessions must be secure and properly managed
├─ Verification:
│  ├─ Session cookie created after login
│  ├─ Cookie is HTTP-only
│  ├─ Cookie is Secure flag set
│  ├─ Session expires after logout
│  └─ Expired sessions redirect to login
└─ Status: Need to Execute
```

---

### Accessibility Requirements

#### REQ_ACC_001: Keyboard navigation
```
├─ Description: Form must be navigable with keyboard
├─ Test Cases:
│  └─ TC_FUNC_005: Keyboard navigation testing
├─ Verification:
│  ├─ Tab key navigates to next field
│  ├─ Shift+Tab navigates to previous field
│  ├─ Enter submits form
│  ├─ Focus visible on all elements
│  └─ Focus trap avoided
└─ Status: Need to Execute
```

---

## TEST CASE TO REQUIREMENT MAPPING

| Test Case ID | Title | REQ_ID | Status | Evidence |
|--------------|-------|--------|--------|----------|
| TC_LOGIN_001 | Login Page Display | REQ_AUTH_002, REQ_UI_002 | ✓ PASS | 4.2s execution |
| TC_LOGIN_002 | Successful Login | REQ_AUTH_001 | ✓ PASS | Dashboard redirect verified |
| TC_LOGIN_003 | Save Username | REQ_AUTH_002 | ✓ PASS | Email retained in field |
| TC_LOGIN_004 | Invalid Credentials | REQ_AUTH_003, REQ_SEC_002 | ⏳ PENDING | To be executed |
| TC_LOGIN_005 | Empty Validation | REQ_AUTH_004 | ⏳ PENDING | To be executed |
| TC_UI_001 | Page Title | REQ_UI_002 | ⏳ PENDING | To be executed |
| TC_UI_002 | Form Elements | REQ_UI_002 | ⏳ PENDING | To be executed |
| TC_UI_003 | Logo Display | REQ_UI_002 | ⏳ PENDING | To be executed |
| TC_UI_004 | Responsive Design | REQ_UI_001 | ⏳ PENDING | To be executed |
| TC_UI_005 | Page Load Time | REQ_UI_003 | ⏳ PENDING | To be executed |
| TC_FUNC_001 | Remember Me | REQ_AUTH_005 | ⏳ PENDING | To be executed |
| TC_FUNC_002 | Forgot Password | REQ_AUTH_006 | ⏳ PENDING | To be executed |
| TC_FUNC_003 | Password Visibility | REQ_SEC_001 | ⏳ PENDING | To be executed |
| TC_FUNC_004 | Form Submission | REQ_AUTH_001, REQ_SEC_002 | ✓ PASS | Form data verified |
| TC_FUNC_005 | Keyboard Navigation | REQ_ACC_001 | ⏳ PENDING | To be executed |

---

## REQUIREMENT COVERAGE ANALYSIS

### Total Requirements: 12
- ✓ Implemented: 12 (100%)
- ⏳ In Testing: 5
- ✓ Fully Tested: 4
- ⏳ Partially Tested: 1

### Test Case Coverage: 15
- ✓ Passed: 4
- ⏳ Pending: 11
- ✗ Failed: 0
- Coverage: 26.7% (4 of 15 tests passed)

---

## TRACEABILITY METRICS

| Metric | Value | Status |
|--------|-------|--------|
| Requirements Coverage | 100% | ✓ Complete |
| Test Case Coverage | 100% | ✓ Complete |
| Requirement-to-Test linking | 100% | ✓ Complete |
| Test execution rate | 26.7% | ⏳ In Progress |
| Test pass rate (executed) | 100% | ✓ Good |

---

## MISSING COVERAGE

| Area | Requirement | Impact | Priority |
|------|-------------|--------|----------|
| Error Handling | REQ_AUTH_003 | Users can't see error messages | High |
| Field Validation | REQ_AUTH_004 | Empty fields not validated | High |
| Password Security | REQ_SEC_001 | Password visibility not tested | Medium |
| Keyboard Access | REQ_ACC_001 | Users can't navigate with keyboard | Medium |
| Performance | REQ_UI_003 | Load time not verified | Medium |

---

## NEXT STEPS

1. ✓ Complete automated login tests (DONE)
2. ⏳ Execute remaining 11 test cases
3. ⏳ Document all bugs found
4. ⏳ Generate final test report with evidence
5. ⏳ Push to GitHub with all documentation
6. ⏳ Set up Jenkins CI/CD pipeline
