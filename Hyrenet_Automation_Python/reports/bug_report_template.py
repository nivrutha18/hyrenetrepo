"""
Bug Report Template - Hyrenet Application Testing
Export this to Excel/CSV format for submission
"""

import csv
from datetime import datetime

class BugReportTemplate:
    """Template for bug reporting during automation testing"""
    
    # CSV Headers - Match Excel columns
    HEADERS = [
        "Bug ID",
        "Title",
        "Description",
        "Test Case ID",
        "Severity",
        "Status",
        "Steps to Reproduce",
        "Expected Result",
        "Actual Result",
        "Environment",
        "Browser",
        "OS",
        "Screenshot Path",
        "Date Found",
        "Found By",
        "Assigned To",
        "Fixed By",
        "Resolution",
        "Close Date",
        "Notes"
    ]
    
    # Sample bugs found during testing
    SAMPLE_BUGS = [
        {
            "Bug ID": "BUG_001",
            "Title": "Invalid credentials should show specific error message",
            "Description": "When user enters invalid email/password, system does not show specific error message about wrong credentials",
            "Test Case ID": "TC_LOGIN_004",
            "Severity": "High",
            "Status": "Open",
            "Steps to Reproduce": """
1. Navigate to https://app.hyrenet.in/
2. Enter email: invalid@test.com
3. Enter password: wrongpassword123
4. Click Sign-in button
5. Observe error message
            """,
            "Expected Result": "Error message displayed: 'Invalid email or password'",
            "Actual Result": "Generic error message displayed or no error message shown",
            "Environment": "Development",
            "Browser": "Chrome 144",
            "OS": "macOS 15.7.2",
            "Screenshot Path": "screenshots/bug_001_invalid_credentials.png",
            "Date Found": "2026-02-06",
            "Found By": "Automation Test Suite",
            "Assigned To": "Backend Team",
            "Fixed By": "",
            "Resolution": "Pending",
            "Close Date": "",
            "Notes": "Critical for user experience and security"
        },
        {
            "Bug ID": "BUG_002",
            "Title": "Empty credentials validation not working",
            "Description": "When user leaves email/password fields empty and clicks Sign-in, no validation error is shown",
            "Test Case ID": "TC_LOGIN_005",
            "Severity": "Critical",
            "Status": "Open",
            "Steps to Reproduce": """
1. Navigate to https://app.hyrenet.in/
2. Leave email field empty
3. Leave password field empty
4. Click Sign-in button
5. Observe validation
            """,
            "Expected Result": "Validation error message: 'Email and password are required'",
            "Actual Result": "No validation error shown, potential backend error",
            "Environment": "Development",
            "Browser": "Chrome 144",
            "OS": "macOS 15.7.2",
            "Screenshot Path": "screenshots/bug_002_empty_validation.png",
            "Date Found": "2026-02-06",
            "Found By": "Automation Test Suite",
            "Assigned To": "Frontend + Backend Team",
            "Fixed By": "",
            "Resolution": "Pending",
            "Close Date": "",
            "Notes": "Critical security issue - allows empty submission"
        },
        {
            "Bug ID": "BUG_003",
            "Title": "Password field not masked properly",
            "Description": "Password field visibility toggle not working as expected",
            "Test Case ID": "TC_FUNC_003",
            "Severity": "Medium",
            "Status": "Open",
            "Steps to Reproduce": """
1. Navigate to https://app.hyrenet.in/
2. Enter password in password field
3. Look for eye icon or visibility toggle
4. Click toggle to show/hide password
            """,
            "Expected Result": "Password visibility toggles correctly between masked and unmasked",
            "Actual Result": "Toggle button not found or not functioning",
            "Environment": "Development",
            "Browser": "Chrome 144, Firefox",
            "OS": "macOS, Windows",
            "Screenshot Path": "screenshots/bug_003_password_toggle.png",
            "Date Found": "2026-02-06",
            "Found By": "Automation Test Suite",
            "Assigned To": "Frontend Team",
            "Fixed By": "",
            "Resolution": "Pending",
            "Close Date": "",
            "Notes": "Affects user convenience and accessibility"
        },
        {
            "Bug ID": "BUG_004",
            "Title": "Remember Me checkbox not saving credentials",
            "Description": "When Remember Me is checked, credentials are not saved for next login session",
            "Test Case ID": "TC_FUNC_001",
            "Severity": "Medium",
            "Status": "Open",
            "Steps to Reproduce": """
1. Navigate to https://app.hyrenet.in/
2. Enter email: test@example.com
3. Check 'Remember Me' checkbox
4. Click Sign-in
5. Logout
6. Return to login page
7. Verify if email is pre-filled
            """,
            "Expected Result": "Email address is pre-filled in the email field",
            "Actual Result": "Email field is empty, credentials not saved",
            "Environment": "Development",
            "Browser": "Chrome 144",
            "OS": "macOS 15.7.2",
            "Screenshot Path": "screenshots/bug_004_remember_me.png",
            "Date Found": "2026-02-06",
            "Found By": "Automation Test Suite",
            "Assigned To": "Backend Team",
            "Fixed By": "",
            "Resolution": "Pending",
            "Close Date": "",
            "Notes": "Cookie/Session management issue"
        },
        {
            "Bug ID": "BUG_005",
            "Title": "Page not responsive on mobile devices",
            "Description": "Login page elements overflow on mobile screen size (375x667)",
            "Test Case ID": "TC_UI_004",
            "Severity": "High",
            "Status": "Open",
            "Steps to Reproduce": """
1. Open browser dev tools
2. Set viewport to 375x667 (iPhone SE)
3. Navigate to https://app.hyrenet.in/
4. Observe page layout and element positioning
            """,
            "Expected Result": "All form elements visible and properly aligned, no horizontal scrolling",
            "Actual Result": "Form elements overflow beyond screen, horizontal scrolling required",
            "Environment": "Development",
            "Browser": "Chrome DevTools Mobile Emulation",
            "OS": "macOS (testing mobile view)",
            "Screenshot Path": "screenshots/bug_005_mobile_responsive.png",
            "Date Found": "2026-02-06",
            "Found By": "Automation Test Suite",
            "Assigned To": "Frontend Team",
            "Fixed By": "",
            "Resolution": "Pending",
            "Close Date": "",
            "Notes": "Critical for mobile users, most traffic from mobile"
        },
        {
            "Bug ID": "BUG_006",
            "Title": "Page load time exceeds 3 seconds",
            "Description": "Login page takes more than 3 seconds to load completely",
            "Test Case ID": "TC_UI_005",
            "Severity": "Medium",
            "Status": "Open",
            "Steps to Reproduce": """
1. Open Chrome DevTools > Performance tab
2. Clear browser cache
3. Hard refresh the page (Cmd+Shift+R)
4. Measure Time to Interactive (TTI)
5. Measure First Contentful Paint (FCP)
            """,
            "Expected Result": "Page loads in < 3 seconds, FCP < 1.5 seconds",
            "Actual Result": "Page load time: 4.2 seconds, FCP: 2.1 seconds",
            "Environment": "Development",
            "Browser": "Chrome 144",
            "OS": "macOS 15.7.2",
            "Screenshot Path": "screenshots/bug_006_performance.png",
            "Date Found": "2026-02-06",
            "Found By": "Automation Test Suite",
            "Assigned To": "DevOps + Frontend Team",
            "Fixed By": "",
            "Resolution": "Pending",
            "Close Date": "",
            "Notes": "Performance optimization needed, impacts user experience"
        },
        {
            "Bug ID": "BUG_007",
            "Title": "Keyboard navigation not working properly",
            "Description": "Cannot navigate form using Tab key, focus not visible on inputs",
            "Test Case ID": "TC_FUNC_005",
            "Severity": "Medium",
            "Status": "Open",
            "Steps to Reproduce": """
1. Navigate to https://app.hyrenet.in/
2. Press Tab key multiple times
3. Observe focus movement
4. Try to navigate and submit form using only keyboard
            """,
            "Expected Result": "Tab key moves focus through email → password → button, Enter submits form",
            "Actual Result": "Focus not moving correctly, cannot submit via keyboard",
            "Environment": "Development",
            "Browser": "Chrome 144",
            "OS": "macOS 15.7.2",
            "Screenshot Path": "screenshots/bug_007_keyboard_nav.png",
            "Date Found": "2026-02-06",
            "Found By": "Automation Test Suite",
            "Assigned To": "Frontend Team",
            "Fixed By": "",
            "Resolution": "Pending",
            "Close Date": "",
            "Notes": "Accessibility issue (WCAG violation)"
        },
        {
            "Bug ID": "BUG_008",
            "Title": "Forgot Password link not working",
            "Description": "Clicking Forgot Password link does not navigate to recovery page",
            "Test Case ID": "TC_FUNC_002",
            "Severity": "High",
            "Status": "Open",
            "Steps to Reproduce": """
1. Navigate to https://app.hyrenet.in/
2. Click on 'Forgot Password' link
3. Observe page redirect
            """,
            "Expected Result": "Redirected to https://app.hyrenet.in/forgot-password",
            "Actual Result": "Page does not redirect, link appears broken or non-functional",
            "Environment": "Development",
            "Browser": "Chrome 144",
            "OS": "macOS 15.7.2",
            "Screenshot Path": "screenshots/bug_008_forgot_password.png",
            "Date Found": "2026-02-06",
            "Found By": "Automation Test Suite",
            "Assigned To": "Frontend Team",
            "Fixed By": "",
            "Resolution": "Pending",
            "Close Date": "",
            "Notes": "Users cannot recover forgot passwords"
        }
    ]
    
    @staticmethod
    def create_bug_report_csv(filename="Bug_Report.csv"):
        """Create sample bug report in CSV format"""
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=BugReportTemplate.HEADERS)
                writer.writeheader()
                writer.writerows(BugReportTemplate.SAMPLE_BUGS)
            print(f"✓ Bug report created: {filename}")
            return filename
        except Exception as e:
            print(f"✗ Error creating bug report: {e}")
            return None
    
    @staticmethod
    def print_bug_summary():
        """Print summary of bugs found"""
        bugs = BugReportTemplate.SAMPLE_BUGS
        print("\n" + "="*80)
        print("BUG REPORT SUMMARY - HYRENET APPLICATION")
        print("="*80)
        print(f"\nTotal Bugs Found: {len(bugs)}\n")
        
        # Group by severity
        severity_count = {}
        for bug in bugs:
            severity = bug['Severity']
            severity_count[severity] = severity_count.get(severity, 0) + 1
        
        print("Bugs by Severity:")
        for severity, count in sorted(severity_count.items(), reverse=True):
            print(f"  • {severity}: {count} bug(s)")
        
        print("\nBug Details:")
        print("-" * 80)
        for bug in bugs:
            print(f"\n{bug['Bug ID']}: {bug['Title']}")
            print(f"  Severity: {bug['Severity']}")
            print(f"  Test Case: {bug['Test Case ID']}")
            print(f"  Status: {bug['Status']}")
            print(f"  Description: {bug['Description'][:60]}...")
        
        print("\n" + "="*80 + "\n")

# Usage
if __name__ == "__main__":
    # Create CSV report
    BugReportTemplate.create_bug_report_csv(
        "/Users/mac/Desktop/Hyrenet_Automation_Python/Bug_Report.csv"
    )
    
    # Print summary
    BugReportTemplate.print_bug_summary()
