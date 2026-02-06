# Test Scenarios - Hyrenet Automation Testing

## Project: Hyrenet Application Testing
**Framework:** Python Selenium with Pytest  
**Application:** https://app.hyrenet.in/  
**Test Environment:** Cross-browser (Chrome/Firefox/Safari), Cross-platform (macOS/Windows/Linux)

---

## 1. LOGIN FUNCTIONALITY TEST SCENARIOS

### Scenario 1.1: Login Page Display
**Objective:** Verify login page loads correctly with all required elements  
**Pre-conditions:** User accesses the application URL
**Steps:**
- Navigate to https://app.hyrenet.in/
- Wait for page to load completely
- Verify email input field is visible
- Verify password input field is visible
- Verify Sign-in button is visible
- Verify "Forgot Password" link is visible
- Verify "Sign up" link is visible

**Expected Result:** All login page elements are displayed correctly

---

### Scenario 1.2: Successful Login
**Objective:** User can login with valid credentials and access dashboard  
**Pre-conditions:** User has valid account credentials
**Steps:**
- Navigate to login page
- Enter valid email: hyrenet+bugathon@guvi.in
- Enter valid password: hyrenettest@123
- Click Sign-in button
- Wait for page redirect

**Expected Result:** User is redirected to dashboard (https://app.hyrenet.in/dashboard)  
**Bug Detection:** Check if redirect happens, check user session is created

---

### Scenario 1.3: Username Persistence
**Objective:** Verify username is retained in email field for future logins  
**Pre-conditions:** "Remember Me" feature is available
**Steps:**
- Enter email: hyrenet+bugathon@guvi.in
- Clear the field
- Enter again and verify value is retained
- Refresh page
- Check if email persists (if Remember Me was checked)

**Expected Result:** Email field retains user input for quick re-login  
**Bug Detection:** Data loss, field clearing issues

---

### Scenario 1.4: Invalid Credentials
**Objective:** System shows error for invalid user credentials  
**Pre-conditions:** None
**Steps:**
- Navigate to login page
- Enter invalid email: invalid@test.com
- Enter invalid password: wrongpassword
- Click Sign-in button

**Expected Result:** Error message is displayed (e.g., "Invalid credentials")  
**Bug Detection:** Missing error handling, unclear error messages

---

### Scenario 1.5: Empty Credentials Validation
**Objective:** System validates mandatory fields  
**Pre-conditions:** None
**Steps:**
- Navigate to login page
- Leave email field empty
- Leave password field empty
- Click Sign-in button

**Expected Result:** Validation error message appears  
**Bug Detection:** Missing field validation, security issues

---

## 2. UI FUNCTIONALITY TEST SCENARIOS

### Scenario 2.1: Page Title Verification
**Objective:** Verify correct page title for SEO and browser tab display  
**Steps:**
- Load login page
- Get page title
- Verify it matches expected title

**Expected Result:** Page title is "Hyre" or application-specific name  
**Bug Detection:** Incorrect meta tags, title changes

---

### Scenario 2.2: Login Form Elements
**Objective:** Verify all form elements are properly rendered  
**Steps:**
- Load login page
- Verify input fields have proper HTML structure
- Check for proper labels and placeholders
- Verify input field types (email, password)

**Expected Result:** All form elements have correct attributes  
**Bug Detection:** Missing accessibility features, incorrect input types

---

### Scenario 2.3: Logo Display
**Objective:** Verify company logo is displayed on login page  
**Steps:**
- Load login page
- Check for logo element
- Verify logo is visible and clickable
- Verify logo links to home/dashboard

**Expected Result:** Logo is visible and functional  
**Bug Detection:** Broken images, missing logo

---

### Scenario 2.4: Responsive Design
**Objective:** Application works properly on different screen sizes  
**Pre-conditions:** Test on multiple screen resolutions
**Steps:**
- Load page on desktop (1920x1080)
- Load page on tablet (768x1024)
- Load page on mobile (375x667)
- Verify all elements are visible and clickable

**Expected Result:** Layout adjusts properly on all screen sizes  
**Bug Detection:** UI elements overflow, unclickable buttons on mobile

---

### Scenario 2.5: Page Load Time
**Objective:** Verify application loads within acceptable time  
**Steps:**
- Clear browser cache
- Measure page load time
- Verify load time < 3 seconds

**Expected Result:** Page loads in < 3 seconds  
**Bug Detection:** Performance issues, slow scripts

---

## 3. FUNCTIONAL TEST SCENARIOS

### Scenario 3.1: Remember Me Toggle
**Objective:** Remember Me checkbox saves credentials for next login  
**Steps:**
- Enter email and password
- Check "Remember Me" checkbox
- Click Sign-in
- Logout (if possible)
- Return to login page
- Verify credentials are pre-filled

**Expected Result:** Credentials are automatically filled on next visit  
**Bug Detection:** Session not saved, cookies not created

---

### Scenario 3.2: Forgot Password Navigation
**Objective:** Forgot Password link navigates to password recovery  
**Steps:**
- Click "Forgot Password" link
- Verify redirect to forgot password page
- Verify password recovery form loads

**Expected Result:** User is redirected to /forgot-password page  
**Bug Detection:** Non-functional links, wrong redirect

---

### Scenario 3.3: Password Visibility Toggle
**Objective:** User can toggle password visibility  
**Steps:**
- Enter password in field
- Look for eye icon or visibility toggle
- Click toggle to show password
- Verify password is visible
- Click again to hide password

**Expected Result:** Password visibility toggles correctly  
**Bug Detection:** Hidden password fields, broken toggle

---

### Scenario 3.4: Form Submission
**Objective:** Form submits correctly with all required data  
**Steps:**
- Fill all required fields
- Submit form
- Monitor network request
- Verify POST request contains all data

**Expected Result:** All form data is submitted to server  
**Bug Detection:** Missing fields, data loss, submission failures

---

### Scenario 3.5: Keyboard Navigation
**Objective:** User can navigate form using keyboard (Tab, Enter)  
**Steps:**
- Tab through form fields
- Verify focus moves to next field
- Press Tab on last field
- Verify focus moves to Login button
- Press Enter to submit

**Expected Result:** Full keyboard navigation works  
**Bug Detection:** Tab order issues, keyboard traps

---

## Browser Compatibility Matrix

| Browser | Version | Status |
|---------|---------|--------|
| Chrome | Latest | ✓ Test |
| Firefox | Latest | ✓ Test |
| Safari | Latest | ✓ Test |
| Edge | Latest | ✓ Test |

---

## Platform Compatibility Matrix

| Platform | Version | Status |
|----------|---------|--------|
| macOS | 12+ | ✓ Test |
| Windows | 10/11 | ✓ Test |
| Linux | Ubuntu 20+ | ✓ Test |
| iOS | 14+ | ✓ Test |
| Android | 10+ | ✓ Test |

---

## Bug Detection Checklist

- [ ] Broken elements (buttons, links not working)
- [ ] Missing error handling
- [ ] Data validation issues
- [ ] Performance problems (slow loading)
- [ ] Security issues (plaintext passwords, CSRF)
- [ ] Accessibility problems (missing labels, bad contrast)
- [ ] Responsive design issues
- [ ] Cross-browser compatibility issues
- [ ] Session management problems
- [ ] API/Backend integration issues
